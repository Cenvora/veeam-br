//! Find which REST API version, and which port, a VBR server answers on, without logging in.
//!
//! The REST API has no endpoint that reports its versions: every request carries an
//! `x-api-version` header the caller picks. What a server does publish is one Swagger
//! document per version it serves, so probing `/swagger/v{version}/swagger.json` reveals
//! the set. Detection is best-effort: a server that answers nothing gives `Ok(None)`, so
//! the caller can fall back to a version of its own choosing.

use std::net::Ipv6Addr;
use std::time::Duration;

use futures::future::join_all;
use serde::Deserialize;
use url::Url;

use crate::generated::KNOWN_VERSIONS;
use crate::{ApiVersion, Error, Result};

/// Ports the REST API answers on, most current first. VBR 13.1 serves it on 443 and still
/// answers on 9419, the only port on older releases, which Veeam has said it will remove.
pub const DEFAULT_PORTS: [u16; 2] = [443, 9419];

/// TLS and timeout settings for the probes.
#[derive(Clone, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ProbeOptions {
    /// Verify the server's TLS certificate (VBR ships a self-signed one).
    #[serde(default = "yes")]
    pub verify_tls: bool,
    /// Extra PEM CA certificate(s) to trust, e.g. the VBR server's own.
    #[serde(default)]
    pub ca_pem: Option<String>,
    /// Per-probe timeout. Probes run concurrently, so this bounds the whole detection.
    #[serde(default = "probe_timeout")]
    pub timeout_secs: f64,
    /// Only these versions count as found (e.g. `["1.3-rev1"]`); `None` means all known ones.
    #[serde(default)]
    pub versions: Option<Vec<String>>,
}

impl ProbeOptions {
    /// `served` limited to [`versions`](Self::versions), or an error naming a bad entry.
    fn keep(&self, served: Vec<ApiVersion>) -> Result<Vec<ApiVersion>> {
        let Some(wanted) = &self.versions else {
            return Ok(served);
        };
        let wanted = wanted
            .iter()
            .map(|v| v.parse())
            .collect::<Result<Vec<ApiVersion>>>()?;
        Ok(served.into_iter().filter(|v| wanted.contains(v)).collect())
    }
}

impl Default for ProbeOptions {
    fn default() -> Self {
        Self {
            verify_tls: true,
            ca_pem: None,
            timeout_secs: probe_timeout(),
            versions: None,
        }
    }
}

fn yes() -> bool {
    true
}
fn probe_timeout() -> f64 {
    8.0
}

/// Where a server's REST API answers.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct RestApiEndpoint {
    pub port: u16,
    pub api_version: ApiVersion,
}

/// The newest API version that both this library and the server at `base_url` speak,
/// or `None` if no Swagger document answered.
pub async fn detect_api_version(base_url: &str, opts: &ProbeOptions) -> Result<Option<ApiVersion>> {
    let base = parse_base(base_url)?;
    let http = build_http(
        opts.verify_tls,
        opts.ca_pem.as_deref(),
        opts.timeout_secs,
        false,
    )?;
    let (served, _) = served_versions(&http, &base).await;
    Ok(opts.keep(served)?.into_iter().max())
}

/// Find the port and API version at once. `ports` are tried in order of preference (the
/// first port that serves any known version wins, with the newest version served on it);
/// an empty slice means [`DEFAULT_PORTS`]. `host` is a name or address without scheme or port.
pub async fn detect_rest_api(
    host: &str,
    ports: &[u16],
    opts: &ProbeOptions,
) -> Result<Option<RestApiEndpoint>> {
    let host = host_for_url(host)?;
    let ports = if ports.is_empty() {
        &DEFAULT_PORTS[..]
    } else {
        ports
    };
    let http = build_http(
        opts.verify_tls,
        opts.ca_pem.as_deref(),
        opts.timeout_secs,
        false,
    )?;
    let bases = ports
        .iter()
        .map(|port| parse_base(&format!("https://{host}:{port}")).map(|base| (*port, base)))
        .collect::<Result<Vec<_>>>()?;
    pick_endpoint(&http, &bases, opts).await
}

/// The first of `bases` (in order) that serves any known version, with its newest one.
async fn pick_endpoint(
    http: &reqwest::Client,
    bases: &[(u16, Url)],
    opts: &ProbeOptions,
) -> Result<Option<RestApiEndpoint>> {
    let sweeps = join_all(bases.iter().map(|(_, base)| served_versions(http, base))).await;
    for ((port, _), (served, _)) in bases.iter().zip(sweeps) {
        if let Some(api_version) = opts.keep(served)?.into_iter().max() {
            return Ok(Some(RestApiEndpoint {
                port: *port,
                api_version,
            }));
        }
    }
    Ok(None)
}

/// Every known version whose Swagger document answers HTTP 2xx on `base`, plus the first
/// transport error seen (for callers that must explain an empty result).
pub(crate) async fn served_versions(
    http: &reqwest::Client,
    base: &Url,
) -> (Vec<ApiVersion>, Option<reqwest::Error>) {
    let probes = KNOWN_VERSIONS.iter().map(|v| async move {
        let mut url = base.clone();
        url.set_path(&format!(
            "{}/swagger/v{}/swagger.json",
            base.path().trim_end_matches('/'),
            v
        ));
        // send() resolves once the headers arrive; the multi-MB body is never read.
        match http.get(url).send().await {
            Ok(r) if r.status().is_success() => Ok(Some(*v)),
            Ok(_) => Ok(None),
            Err(e) => Err(e),
        }
    });
    let mut served = Vec::new();
    let mut first_error = None;
    for result in join_all(probes).await {
        match result {
            Ok(Some(v)) => served.push(v),
            Ok(None) => {}
            Err(e) => {
                first_error.get_or_insert(e);
            }
        }
    }
    (served, first_error)
}

pub(crate) fn parse_base(base_url: &str) -> Result<Url> {
    let base = Url::parse(base_url.trim_end_matches('/'))
        .map_err(|e| Error::Config(format!("base_url: {e}")))?;
    if !matches!(base.scheme(), "https" | "http") {
        return Err(Error::Config("base_url must be http(s)".into()));
    }
    Ok(base)
}

pub(crate) fn build_http(
    verify_tls: bool,
    ca_pem: Option<&str>,
    timeout_secs: f64,
    follow_redirects: bool,
) -> Result<reqwest::Client> {
    // ring keeps the build free of cmake/nasm (aws-lc) on every platform we ship.
    // Its provider lacks post-quantum key exchange, which VBR servers do not offer.
    #[allow(deprecated)]
    let _ = rustls::crypto::ring::default_provider().install_default();
    let timeout = Duration::try_from_secs_f64(timeout_secs)
        .ok()
        .filter(|t| !t.is_zero())
        .ok_or_else(|| Error::Config(format!("timeout must be positive, got {timeout_secs}")))?;
    let mut builder = reqwest::Client::builder()
        .timeout(timeout)
        .user_agent(concat!("veeam-br-core/", env!("CARGO_PKG_VERSION")))
        .redirect(if follow_redirects {
            reqwest::redirect::Policy::default()
        } else {
            reqwest::redirect::Policy::none()
        })
        .tls_danger_accept_invalid_certs(!verify_tls);
    if let Some(pem) = ca_pem {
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

/// `host` as it goes between `https://` and `:port`: IPv6 addresses get brackets.
fn host_for_url(host: &str) -> Result<String> {
    let host = host.trim();
    let bare = host.trim_start_matches('[').trim_end_matches(']');
    if bare.parse::<Ipv6Addr>().is_ok() {
        return Ok(format!("[{bare}]"));
    }
    if host.is_empty()
        || host.contains(['/', ':', '@', '?', '#', '[', ']'])
        || host.contains(char::is_whitespace)
    {
        return Err(Error::Config(format!(
            "host must be a name or address without scheme or port, got {host:?}"
        )));
    }
    Ok(host.to_string())
}

#[cfg(test)]
mod tests {
    use super::*;
    use wiremock::matchers::{method, path};
    use wiremock::{Mock, MockServer, ResponseTemplate};

    async fn serving(versions: &[&str]) -> MockServer {
        let server = MockServer::start().await;
        for v in versions {
            Mock::given(method("GET"))
                .and(path(format!("/swagger/v{v}/swagger.json")))
                .respond_with(ResponseTemplate::new(200))
                .mount(&server)
                .await;
        }
        server
    }

    #[tokio::test]
    async fn preferred_port_wins_over_newer_version() {
        let preferred = serving(&["1.3-rev1", "1.3-rev2"]).await;
        let legacy = serving(&["1.3-rev3"]).await;
        let silent = serving(&[]).await;
        let http = build_http(false, None, 5.0, false).unwrap();
        let base = |s: &MockServer| Url::parse(&s.uri()).unwrap();
        let bases = [
            (1, base(&silent)),
            (443, base(&preferred)),
            (9419, base(&legacy)),
        ];
        let all = ProbeOptions::default();
        let found = pick_endpoint(&http, &bases, &all).await.unwrap().unwrap();
        assert_eq!(found.port, 443);
        assert_eq!(found.api_version.to_string(), "1.3-rev2");
        assert_eq!(pick_endpoint(&http, &bases[..1], &all).await.unwrap(), None);
        // A versions filter skips ports that serve none of them.
        let only = ProbeOptions {
            versions: Some(vec!["1.3-rev3".into()]),
            ..Default::default()
        };
        let found = pick_endpoint(&http, &bases, &only).await.unwrap().unwrap();
        assert_eq!(
            (found.port, found.api_version.to_string()),
            (9419, "1.3-rev3".into())
        );
        let bad = ProbeOptions {
            versions: Some(vec!["nope".into()]),
            ..Default::default()
        };
        assert!(pick_endpoint(&http, &bases, &bad).await.is_err());
    }

    #[tokio::test]
    async fn detect_api_version_newest_or_none() {
        let server = serving(&["1.2-rev1", "1.3-rev0"]).await;
        let opts = ProbeOptions {
            verify_tls: false,
            ..Default::default()
        };
        let v = detect_api_version(&server.uri(), &opts).await.unwrap();
        assert_eq!(v.unwrap().to_string(), "1.3-rev0");
        let older = ProbeOptions {
            versions: Some(vec!["1.2-rev1".into()]),
            ..opts.clone()
        };
        let v = detect_api_version(&server.uri(), &older).await.unwrap();
        assert_eq!(v.unwrap().to_string(), "1.2-rev1");
        let none = serving(&[]).await;
        assert_eq!(detect_api_version(&none.uri(), &opts).await.unwrap(), None);
        // Nothing listening: still None, not an error.
        let closed = ProbeOptions {
            timeout_secs: 2.0,
            ..opts.clone()
        };
        assert_eq!(
            detect_api_version("http://127.0.0.1:9", &closed)
                .await
                .unwrap(),
            None
        );
        assert!(detect_api_version("ftp://x", &opts).await.is_err());
        assert!(build_http(true, None, 0.0, false).is_err());
    }

    #[test]
    fn hosts() {
        assert_eq!(host_for_url("vbr.example.com").unwrap(), "vbr.example.com");
        assert_eq!(host_for_url("10.0.0.5").unwrap(), "10.0.0.5");
        assert_eq!(host_for_url("fe80::1").unwrap(), "[fe80::1]");
        assert_eq!(host_for_url("[::1]").unwrap(), "[::1]");
        for bad in ["", "https://vbr", "vbr:9419", "vbr/api", "user@vbr", "a b"] {
            assert!(host_for_url(bad).is_err(), "{bad} accepted");
        }
    }
}
