use std::fmt;
use std::time::{Duration, Instant};

use futures::future::join_all;
use reqwest::{Method, StatusCode};
use serde::Deserialize;
use serde_json::{Map, Value};
use tokio::sync::Mutex;
use url::Url;

use crate::generated::KNOWN_VERSIONS;
use crate::operation::{BodyKind, Operation, ParamLocation, ResponseKind};
use crate::{ApiVersion, Error, Result};

/// Refresh the access token this long before VBR says it expires.
const EXPIRY_MARGIN: Duration = Duration::from_secs(60);
/// Page size for [`Client::call_all`] when the caller sets none (the spec's default).
const DEFAULT_PAGE: u64 = 200;
const DETECT_TIMEOUT: Duration = Duration::from_secs(10);

/// How to reach and log in to one VBR server.
#[derive(Clone, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Config {
    /// e.g. `https://vbr.example.com:9419`
    pub base_url: String,
    pub username: String,
    pub password: String,
    /// `None` detects the newest version both sides speak.
    #[serde(default)]
    pub api_version: Option<String>,
    /// Verify the server's TLS certificate (VBR ships a self-signed one).
    #[serde(default = "yes")]
    pub verify_tls: bool,
    /// Extra PEM CA certificate(s) to trust, e.g. the VBR server's own.
    #[serde(default)]
    pub ca_pem: Option<String>,
    #[serde(default = "default_timeout")]
    pub timeout_secs: u64,
}

fn yes() -> bool {
    true
}
fn default_timeout() -> u64 {
    30
}

impl fmt::Debug for Config {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.debug_struct("Config")
            .field("base_url", &self.base_url)
            .field("username", &self.username)
            .field("password", &"<redacted>")
            .field("api_version", &self.api_version)
            .field("verify_tls", &self.verify_tls)
            .finish_non_exhaustive()
    }
}

struct Token {
    access: String,
    refresh: Option<String>,
    expires_at: Instant,
}

#[derive(Deserialize)]
struct TokenResponse {
    access_token: String,
    #[serde(default)]
    refresh_token: Option<String>,
    #[serde(default)]
    expires_in: Option<u64>,
}

/// An authenticated client bound to one server and one negotiated API version.
///
/// Cheap to share: wrap it in an `Arc` and call it from many tasks. Token refresh is
/// serialised, so concurrent callers refresh once.
pub struct Client {
    http: reqwest::Client,
    base: Url,
    version: ApiVersion,
    username: String,
    password: String,
    token: Mutex<Option<Token>>,
}

impl fmt::Debug for Client {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.debug_struct("Client")
            .field("base", &self.base.as_str())
            .field("version", &self.version.to_string())
            .finish_non_exhaustive()
    }
}

impl Client {
    /// Build the HTTP client, settle the API version and log in.
    pub async fn connect(config: Config) -> Result<Self> {
        let base = Url::parse(config.base_url.trim_end_matches('/'))
            .map_err(|e| Error::Config(format!("base_url: {e}")))?;
        if !matches!(base.scheme(), "https" | "http") {
            return Err(Error::Config("base_url must be http(s)".into()));
        }
        let http = build_http(&config)?;
        let version = match config.api_version.as_deref() {
            Some(v) => v.parse()?,
            None => detect_version(&http, &base).await?,
        };
        let client = Self {
            http,
            base,
            version,
            username: config.username,
            password: config.password,
            token: Mutex::new(None),
        };
        client.access_token().await?;
        Ok(client)
    }

    pub fn api_version(&self) -> ApiVersion {
        self.version
    }

    /// Call one operation. `params` holds path and query parameters by wire name or
    /// snake_case name; `body` is the JSON (or form) request body.
    pub async fn call(
        &self,
        op: &str,
        params: &Map<String, Value>,
        body: Option<&Value>,
    ) -> Result<Value> {
        let op = Operation::find(op).ok_or_else(|| Error::UnknownOperation(op.to_string()))?;
        let req = self.prepare(op, params, body)?;
        let token = self.access_token().await?;
        let resp = self.send(&req, &token).await?;
        let resp = if resp.status() == StatusCode::UNAUTHORIZED {
            // The token was revoked or the server restarted: refresh once and retry.
            self.expire(&token).await;
            let token = self.access_token().await?;
            self.send(&req, &token).await?
        } else {
            resp
        };
        read_response(op, resp).await
    }

    /// Call a paginated operation and return every item of every page.
    pub async fn call_all(&self, op_name: &str, params: &Map<String, Value>) -> Result<Vec<Value>> {
        let op =
            Operation::find(op_name).ok_or_else(|| Error::UnknownOperation(op_name.to_string()))?;
        if !op.is_paginated() {
            return Err(Error::Config(format!("{} is not paginated", op.id)));
        }
        let mut params = params.clone();
        let page = params
            .get("limit")
            .and_then(Value::as_u64)
            .unwrap_or(DEFAULT_PAGE)
            .max(1);
        params.insert("limit".into(), page.into());
        let mut skip = params.get("skip").and_then(Value::as_u64).unwrap_or(0);
        let mut items = Vec::new();
        loop {
            params.insert("skip".into(), skip.into());
            let mut result = self.call(op.id, &params, None).await?;
            let data = match result.get_mut("data").map(Value::take) {
                Some(Value::Array(data)) => data,
                _ => {
                    return Err(Error::Unsupported(format!(
                        "{} response has no data array",
                        op.id
                    )));
                }
            };
            let got = data.len() as u64;
            items.extend(data);
            let total = result.pointer("/pagination/total").and_then(Value::as_u64);
            skip += got;
            // Trust the server's total when it sends one: it may cap `limit` below ours.
            let done = match total {
                Some(t) => skip >= t,
                None => got < page,
            };
            if got == 0 || done {
                return Ok(items);
            }
        }
    }

    /// Revoke the session on the server. The client is unusable afterwards.
    pub async fn logout(&self) -> Result<()> {
        let token = self.token.lock().await.take();
        if let Some(token) = token {
            let url = self.url("/api/oauth2/logout")?;
            let resp = self
                .http
                .post(url)
                .header("x-api-version", self.version.to_string())
                .bearer_auth(&token.access)
                .send()
                .await?;
            if !resp.status().is_success() {
                return Err(api_error(resp).await);
            }
        }
        Ok(())
    }

    // ----------------------------------------------------------------- requests

    fn prepare(
        &self,
        op: &'static Operation,
        params: &Map<String, Value>,
        body: Option<&Value>,
    ) -> Result<Prepared> {
        if !op.available_in(self.version) {
            return Err(not_in_version(op.id.to_string(), op.since, self.version));
        }
        let mut path = op.path.to_string();
        let mut query = Vec::new();
        for (key, value) in params {
            let p = op.param(key).ok_or_else(|| Error::UnknownParam {
                op: op.id,
                param: key.clone(),
            })?;
            if value.is_null() {
                continue;
            }
            if !p.available_in(self.version) {
                return Err(not_in_version(
                    format!("{}({})", op.id, p.name),
                    p.since,
                    self.version,
                ));
            }
            match p.location {
                ParamLocation::Path => {
                    let text = scalar(value).ok_or_else(|| {
                        Error::Config(format!(
                            "{}: path parameter {} must be a scalar",
                            op.id, p.name
                        ))
                    })?;
                    let encoded: String =
                        url::form_urlencoded::byte_serialize(text.as_bytes()).collect();
                    path = path.replace(&format!("{{{}}}", p.name), &encoded.replace('+', "%20"));
                }
                ParamLocation::Query => match value {
                    Value::Array(items) => {
                        for item in items {
                            query.push((p.name, scalar(item).unwrap_or_else(|| item.to_string())));
                        }
                    }
                    other => {
                        query.push((p.name, scalar(other).unwrap_or_else(|| other.to_string())))
                    }
                },
            }
        }
        if let Some(missing) = op.params.iter().find(|p| {
            p.location == ParamLocation::Path && path.contains(&format!("{{{}}}", p.name))
        }) {
            return Err(Error::MissingArgument {
                op: op.id,
                what: format!("path parameter {}", missing.snake),
            });
        }
        for p in op
            .params
            .iter()
            .filter(|p| p.required && p.location == ParamLocation::Query)
        {
            if !query.iter().any(|(name, _)| *name == p.name) {
                return Err(Error::MissingArgument {
                    op: op.id,
                    what: format!("query parameter {}", p.snake),
                });
            }
        }
        match (op.body, body) {
            (BodyKind::Binary | BodyKind::Multipart, _) => {
                return Err(Error::Unsupported(format!(
                    "{} (binary/multipart request body)",
                    op.id
                )));
            }
            (BodyKind::None, Some(_)) => {
                return Err(Error::Config(format!("{} takes no request body", op.id)));
            }
            (BodyKind::Json | BodyKind::Form, None) if op.body_required => {
                return Err(Error::MissingArgument {
                    op: op.id,
                    what: "request body".into(),
                });
            }
            _ => {}
        }
        if op.response == ResponseKind::Binary {
            return Err(Error::Unsupported(format!("{} (binary response)", op.id)));
        }
        let method = Method::from_bytes(op.method.as_bytes())
            .map_err(|_| Error::Unsupported(op.method.into()))?;
        let mut url = self.url(&path)?;
        if !query.is_empty() {
            url.query_pairs_mut()
                .extend_pairs(query.iter().map(|(k, v)| (*k, v.as_str())));
        }
        Ok(Prepared {
            method,
            url,
            body_kind: op.body,
            body: body.cloned(),
        })
    }

    async fn send(&self, req: &Prepared, token: &str) -> Result<reqwest::Response> {
        let mut builder = self
            .http
            .request(req.method.clone(), req.url.clone())
            .header("x-api-version", self.version.to_string())
            .bearer_auth(token);
        builder = match (&req.body_kind, &req.body) {
            (BodyKind::Json, Some(body)) => builder.json(body),
            (BodyKind::Form, Some(body)) => builder.form(body),
            _ => builder,
        };
        Ok(builder.send().await?)
    }

    fn url(&self, path: &str) -> Result<Url> {
        let mut url = self.base.clone();
        url.set_path(&format!(
            "{}{}",
            self.base.path().trim_end_matches('/'),
            path
        ));
        Ok(url)
    }

    // ----------------------------------------------------------------- auth

    /// A valid access token, logging in or refreshing first if needed.
    async fn access_token(&self) -> Result<String> {
        let mut slot = self.token.lock().await;
        if let Some(t) = slot.as_ref()
            && Instant::now() + EXPIRY_MARGIN < t.expires_at
        {
            return Ok(t.access.clone());
        }
        let refreshed = match slot.as_ref().and_then(|t| t.refresh.clone()) {
            Some(refresh) => match self
                .grant(&[("grant_type", "refresh_token"), ("refresh_token", &refresh)])
                .await
            {
                Ok(t) => Some(t),
                // A rejected refresh token falls back to the password; anything else
                // (network down) is the caller's error, not a reason to re-send the password.
                Err(Error::Auth { .. }) => None,
                Err(e) => return Err(e),
            },
            None => None,
        };
        let token = match refreshed {
            Some(t) => t,
            None => {
                self.grant(&[
                    ("grant_type", "password"),
                    ("username", &self.username),
                    ("password", &self.password),
                ])
                .await?
            }
        };
        let access = token.access.clone();
        *slot = Some(token);
        Ok(access)
    }

    /// Mark `used` expired so the next caller refreshes, unless someone already has.
    async fn expire(&self, used: &str) {
        let mut slot = self.token.lock().await;
        if let Some(t) = slot.as_mut()
            && t.access == used
        {
            t.expires_at = Instant::now();
        }
    }

    async fn grant(&self, form: &[(&str, &str)]) -> Result<Token> {
        let resp = self
            .http
            .post(self.url("/api/oauth2/token")?)
            .header("x-api-version", self.version.to_string())
            .form(form)
            .send()
            .await?;
        let status = resp.status();
        if !status.is_success() {
            let message = match api_error(resp).await {
                Error::Api { message, .. } => message,
                other => other.to_string(),
            };
            return Err(Error::Auth {
                status: status.as_u16(),
                message,
            });
        }
        let t: TokenResponse = resp.json().await?;
        Ok(Token {
            access: t.access_token,
            refresh: t.refresh_token,
            expires_at: Instant::now() + Duration::from_secs(t.expires_in.unwrap_or(900)),
        })
    }
}

struct Prepared {
    method: Method,
    url: Url,
    body_kind: BodyKind,
    body: Option<Value>,
}

fn build_http(config: &Config) -> Result<reqwest::Client> {
    // ring keeps the build free of cmake/nasm (aws-lc) on every platform we ship.
    // Its provider lacks post-quantum key exchange, which VBR servers do not offer.
    #[allow(deprecated)]
    let _ = rustls::crypto::ring::default_provider().install_default();
    let mut builder = reqwest::Client::builder()
        .timeout(Duration::from_secs(config.timeout_secs))
        .user_agent(concat!("veeam-br-core/", env!("CARGO_PKG_VERSION")))
        .tls_danger_accept_invalid_certs(!config.verify_tls);
    if let Some(pem) = &config.ca_pem {
        for cert in reqwest::Certificate::from_pem_bundle(pem.as_bytes())
            .map_err(|e| Error::Config(format!("ca_pem: {e}")))?
        {
            builder = builder.add_root_certificate(cert);
        }
    }
    builder
        .build()
        .map_err(|e| Error::Config(format!("http client: {e}")))
}

/// The newest version this build knows that the server also serves. VBR has no
/// version endpoint, but it publishes one Swagger document per version it speaks.
async fn detect_version(http: &reqwest::Client, base: &Url) -> Result<ApiVersion> {
    let probes = KNOWN_VERSIONS.iter().map(|v| async move {
        let mut url = base.clone();
        url.set_path(&format!(
            "{}/swagger/v{}/swagger.json",
            base.path().trim_end_matches('/'),
            v
        ));
        match http.get(url).timeout(DETECT_TIMEOUT).send().await {
            Ok(r) if r.status().is_success() => Ok(Some(*v)),
            Ok(_) => Ok(None),
            Err(e) => Err(e),
        }
    });
    let results = join_all(probes).await;
    if let Some(v) = results
        .iter()
        .filter_map(|r| r.as_ref().ok().copied().flatten())
        .max()
    {
        return Ok(v);
    }
    match results.into_iter().find_map(Result::err) {
        Some(e) => Err(Error::VersionDetection(e.to_string())),
        None => Err(Error::VersionDetection(format!(
            "server serves none of {}; set api_version explicitly",
            KNOWN_VERSIONS
                .iter()
                .map(ToString::to_string)
                .collect::<Vec<_>>()
                .join(", ")
        ))),
    }
}

async fn read_response(op: &Operation, resp: reqwest::Response) -> Result<Value> {
    if !resp.status().is_success() {
        return Err(api_error(resp).await);
    }
    let bytes = resp.bytes().await?;
    if bytes.is_empty() || op.response == ResponseKind::Empty {
        return Ok(Value::Null);
    }
    Ok(serde_json::from_slice(&bytes)?)
}

async fn api_error(resp: reqwest::Response) -> Error {
    let status = resp.status().as_u16();
    let text = resp.text().await.unwrap_or_default();
    let parsed: Option<Value> = serde_json::from_str(&text).ok();
    let field = |k: &str| {
        parsed
            .as_ref()
            .and_then(|v| v.get(k))
            .and_then(Value::as_str)
            .map(str::to_string)
    };
    Error::Api {
        status,
        code: field("errorCode").unwrap_or_default(),
        message: field("message")
            .or_else(|| field("error_description"))
            .unwrap_or_else(|| text.chars().take(500).collect()),
    }
}

fn not_in_version(what: String, since: ApiVersion, server: ApiVersion) -> Error {
    Error::NotInVersion {
        what,
        since: since.to_string(),
        server: server.to_string(),
    }
}

fn scalar(v: &Value) -> Option<String> {
    match v {
        Value::String(s) => Some(s.clone()),
        Value::Number(n) => Some(n.to_string()),
        Value::Bool(b) => Some(b.to_string()),
        _ => None,
    }
}
