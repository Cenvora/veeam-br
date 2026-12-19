//! Failure handling, ported from the Python SDK's test suite (veeam-br-python): logins
//! and refreshes that fail in different ways, concurrent callers, timeouts, and version
//! detection against servers that answer badly or not at all. The core owns this
//! behaviour, so these tests cover the Python and Go bindings too.

use std::time::{Duration, Instant};

use futures::future::join_all;
use serde_json::{Map, Value, json};
use veeam_br_core::{
    Client, Config, Error, KNOWN_VERSIONS, ProbeOptions, detect_api_version, detect_rest_api,
};
use wiremock::matchers::{body_string_contains, header, method, path};
use wiremock::{Mock, MockServer, ResponseTemplate};

const VERSION: &str = "1.3-rev3";

fn cfg(uri: &str, timeout_secs: f64) -> Config {
    Config {
        base_url: uri.to_string(),
        username: "svc_account".to_string(),
        password: "s3cret".to_string(),
        api_version: Some(VERSION.to_string()),
        verify_tls: false,
        ca_pem: None,
        timeout_secs,
        follow_redirects: false,
        max_response_bytes: veeam_br_core::DEFAULT_MAX_RESPONSE_BYTES,
    }
}

fn job(id: &str) -> Map<String, Value> {
    Map::from_iter([("id".to_string(), json!(id))])
}

fn token_body(access: &str, refresh: &str) -> Value {
    json!({ "access_token": access, "refresh_token": refresh, "expires_in": 3600 })
}

fn probe(timeout_secs: f64) -> ProbeOptions {
    ProbeOptions {
        verify_tls: false,
        ca_pem: None,
        timeout_secs,
        versions: None,
    }
}

/// A local port with nothing listening on it.
fn closed_port() -> u16 {
    let listener = std::net::TcpListener::bind("127.0.0.1:0").unwrap();
    listener.local_addr().unwrap().port()
}

/// The first password login succeeds with `t1`/`r1`; later ones are up to the test.
async fn mount_first_login(server: &MockServer) {
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .and(body_string_contains("grant_type=password"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .up_to_n_times(1)
        .expect(1)
        .mount(server)
        .await;
}

/// `GET /jobs/j1` refuses `t1`, as after a server restart.
async fn mount_t1_revoked(server: &MockServer) {
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .and(header("authorization", "Bearer t1"))
        .respond_with(ResponseTemplate::new(401))
        .mount(server)
        .await;
}

// ------------------------------------------------------------------- logging in

#[tokio::test]
async fn refused_login_is_an_auth_error_with_the_servers_message() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .respond_with(ResponseTemplate::new(401).set_body_json(json!({
            "error": "invalid_grant",
            "error_description": "Invalid user name or password"
        })))
        .expect(1)
        .mount(&server)
        .await;

    let err = Client::connect(cfg(&server.uri(), 30.0)).await.unwrap_err();
    match err {
        Error::Auth { status, message } => {
            assert_eq!(status, 401);
            assert!(
                message.contains("Invalid user name or password"),
                "{message}"
            );
        }
        other => panic!("expected Auth, got {other:?}"),
    }
}

#[tokio::test]
async fn server_error_at_login_is_not_an_auth_error() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .respond_with(ResponseTemplate::new(500).set_body_string("Internal Server Error"))
        .expect(1)
        .mount(&server)
        .await;

    let err = Client::connect(cfg(&server.uri(), 30.0)).await.unwrap_err();
    assert!(matches!(err, Error::Api { status: 500, .. }), "got {err:?}");
    assert_eq!(err.status(), Some(500));
}

#[tokio::test]
async fn unreachable_server_is_a_transport_error() {
    let url = format!("http://127.0.0.1:{}", closed_port());
    let err = Client::connect(cfg(&url, 5.0)).await.unwrap_err();
    assert!(matches!(err, Error::Transport(_)), "got {err:?}");
}

#[tokio::test]
async fn timeout_must_be_positive() {
    for bad in [0.0, -1.0, f64::NAN] {
        let err = Client::connect(cfg("http://127.0.0.1:1", bad))
            .await
            .unwrap_err();
        assert!(matches!(err, Error::Config(_)), "{bad}: got {err:?}");
    }
}

// ------------------------------------------------------------------- refreshing

#[tokio::test]
async fn refused_refresh_then_refused_password_is_an_auth_error() {
    let server = MockServer::start().await;
    mount_first_login(&server).await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .and(body_string_contains("grant_type=refresh_token"))
        .respond_with(ResponseTemplate::new(400).set_body_json(json!({
            "error": "invalid_grant", "error_description": "unknown refresh token"
        })))
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .and(body_string_contains("grant_type=password"))
        .respond_with(ResponseTemplate::new(401).set_body_json(json!({
            "error": "invalid_grant", "error_description": "password changed"
        })))
        .expect(1)
        .mount(&server)
        .await;
    mount_t1_revoked(&server).await;

    let client = Client::connect(cfg(&server.uri(), 30.0)).await.unwrap();
    let err = client.call("GetJob", &job("j1"), None).await.unwrap_err();
    assert!(
        matches!(err, Error::Auth { status: 401, .. }),
        "got {err:?}"
    );
}

/// A refresh that never answers says nothing about the credentials, so the password is
/// not sent again.
#[tokio::test]
async fn transport_error_during_refresh_does_not_fall_back_to_the_password() {
    let server = MockServer::start().await;
    mount_first_login(&server).await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .and(body_string_contains("grant_type=refresh_token"))
        .respond_with(
            ResponseTemplate::new(200)
                .set_body_json(token_body("t2", "r2"))
                .set_delay(Duration::from_secs(5)),
        )
        .expect(1)
        .mount(&server)
        .await;
    mount_t1_revoked(&server).await;

    let client = Client::connect(cfg(&server.uri(), 0.5)).await.unwrap();
    let err = client.call("GetJob", &job("j1"), None).await.unwrap_err();
    assert!(matches!(err, Error::Transport(_)), "got {err:?}");
    // A password fallback would find the one login mock used up (404, an Auth error),
    // so getting the Transport error shows no fallback was tried.
}

/// Many calls that meet the same revoked token refresh it once, not once each.
#[tokio::test]
async fn concurrent_calls_share_one_refresh() {
    let server = MockServer::start().await;
    mount_first_login(&server).await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .and(body_string_contains("grant_type=refresh_token"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t2", "r2")))
        .expect(1)
        .mount(&server)
        .await;
    mount_t1_revoked(&server).await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .and(header("authorization", "Bearer t2"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({ "id": "j1" })))
        .expect(8)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), 30.0)).await.unwrap();
    let params = job("j1");
    let results = join_all((0..8).map(|_| client.call("GetJob", &params, None))).await;
    for result in results {
        assert_eq!(result.unwrap()["id"], json!("j1"));
    }
}

// ------------------------------------------------------------------- calls

/// Only a 401 is retried (once, after a refresh). Anything else reaches the caller as
/// it is, and the operation is sent exactly once.
#[tokio::test]
async fn errors_other_than_401_are_not_retried() {
    let server = MockServer::start().await;
    mount_first_login(&server).await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .respond_with(ResponseTemplate::new(500).set_body_json(json!({
            "errorCode": "UnexpectedError", "message": "boom"
        })))
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), 30.0)).await.unwrap();
    let err = client.call("GetJob", &job("j1"), None).await.unwrap_err();
    match err {
        Error::Api {
            status,
            code,
            message,
        } => {
            assert_eq!(
                (status, code.as_str(), message.as_str()),
                (500, "UnexpectedError", "boom")
            );
        }
        other => panic!("expected Api, got {other:?}"),
    }
}

#[tokio::test]
async fn undecodable_response_is_an_error_and_not_retried() {
    let server = MockServer::start().await;
    mount_first_login(&server).await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .respond_with(ResponseTemplate::new(200).set_body_string("<html>proxy login</html>"))
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), 30.0)).await.unwrap();
    let err = client.call("GetJob", &job("j1"), None).await.unwrap_err();
    assert!(matches!(err, Error::Json(_)), "got {err:?}");
}

#[tokio::test]
async fn slow_response_hits_the_timeout() {
    let server = MockServer::start().await;
    mount_first_login(&server).await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .respond_with(
            ResponseTemplate::new(200)
                .set_body_json(json!({ "id": "j1" }))
                .set_delay(Duration::from_secs(5)),
        )
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), 0.5)).await.unwrap();
    let started = Instant::now();
    let err = client.call("GetJob", &job("j1"), None).await.unwrap_err();
    assert!(matches!(err, Error::Transport(_)), "got {err:?}");
    assert!(
        started.elapsed() < Duration::from_secs(3),
        "{:?}",
        started.elapsed()
    );
}

// ------------------------------------------------------------------- discovery

fn swagger(version: &str) -> String {
    format!("/swagger/v{version}/swagger.json")
}

async fn mount_swagger(server: &MockServer, version: &str, response: ResponseTemplate) {
    Mock::given(method("GET"))
        .and(path(swagger(version)))
        .respond_with(response)
        .mount(server)
        .await;
}

#[tokio::test]
async fn detects_the_newest_when_the_server_serves_everything() {
    let server = MockServer::start().await;
    for v in KNOWN_VERSIONS {
        mount_swagger(&server, &v.to_string(), ResponseTemplate::new(200)).await;
    }
    let found = detect_api_version(&server.uri(), &probe(5.0))
        .await
        .unwrap();
    assert_eq!(found, KNOWN_VERSIONS.iter().copied().max());
}

#[tokio::test]
async fn probes_only_the_versions_this_build_knows() {
    let server = MockServer::start().await;
    detect_api_version(&server.uri(), &probe(5.0))
        .await
        .unwrap();

    let requests = server.received_requests().await.unwrap();
    let mut seen: Vec<String> = requests.iter().map(|r| r.url.path().to_string()).collect();
    seen.sort();
    let mut known: Vec<String> = KNOWN_VERSIONS
        .iter()
        .map(|v| swagger(&v.to_string()))
        .collect();
    known.sort();
    assert_eq!(seen, known);
}

/// A Swagger document behind a login (401/403) or missing (404) does not count.
#[tokio::test]
async fn returns_none_when_no_version_answers_or_swagger_is_gated() {
    for status in [401u16, 403, 404] {
        let server = MockServer::start().await;
        for v in KNOWN_VERSIONS {
            mount_swagger(&server, &v.to_string(), ResponseTemplate::new(status)).await;
        }
        let found = detect_api_version(&server.uri(), &probe(5.0))
            .await
            .unwrap();
        assert_eq!(found, None, "status {status}");
    }
}

#[tokio::test]
async fn returns_none_when_the_server_is_unreachable() {
    let url = format!("http://127.0.0.1:{}", closed_port());
    let found = detect_api_version(&url, &probe(5.0)).await.unwrap();
    assert_eq!(found, None);
}

/// Probes run at once, so detection takes about one timeout, however many versions.
#[tokio::test]
async fn returns_none_when_every_probe_times_out() {
    let server = MockServer::start().await;
    for v in KNOWN_VERSIONS {
        mount_swagger(
            &server,
            &v.to_string(),
            ResponseTemplate::new(200).set_delay(Duration::from_secs(5)),
        )
        .await;
    }
    let started = Instant::now();
    let found = detect_api_version(&server.uri(), &probe(0.5))
        .await
        .unwrap();
    assert_eq!(found, None);
    assert!(
        started.elapsed() < Duration::from_secs(3),
        "{:?}",
        started.elapsed()
    );
}

#[tokio::test]
async fn a_failing_probe_does_not_hide_the_others() {
    let mut versions: Vec<String> = KNOWN_VERSIONS.iter().map(ToString::to_string).collect();
    versions.sort_by_key(|v| v.parse::<veeam_br_core::ApiVersion>().unwrap());
    let (newest, rest) = versions.split_last().unwrap();
    let (second, older) = rest.split_last().unwrap();

    let server = MockServer::start().await;
    mount_swagger(&server, newest, ResponseTemplate::new(500)).await;
    mount_swagger(
        &server,
        second,
        ResponseTemplate::new(200).set_delay(Duration::from_secs(5)),
    )
    .await;
    for v in older {
        mount_swagger(&server, v, ResponseTemplate::new(200)).await;
    }
    let found = detect_api_version(&server.uri(), &probe(0.5))
        .await
        .unwrap();
    assert_eq!(found.map(|v| v.to_string()), older.last().cloned());
}

#[tokio::test]
async fn detect_rest_api_returns_none_when_no_port_answers() {
    let ports = [closed_port(), closed_port()];
    let found = detect_rest_api("127.0.0.1", &ports, &probe(5.0))
        .await
        .unwrap();
    assert_eq!(found, None);
}

/// Redirects are refused by default: the target must never see a request.
#[tokio::test]
async fn redirects_are_not_followed_by_default() {
    let target = MockServer::start().await;
    Mock::given(wiremock::matchers::any())
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .expect(0)
        .mount(&target)
        .await;
    let front = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .respond_with(
            ResponseTemplate::new(302)
                .insert_header("location", format!("{}/api/oauth2/token", target.uri())),
        )
        .mount(&front)
        .await;
    let err = Client::connect(cfg(&front.uri(), 5.0)).await.unwrap_err();
    assert!(
        matches!(err, Error::Auth { status: 302, .. }),
        "got {err:?}"
    );
}

/// A response over the limit fails fast instead of being buffered.
#[tokio::test]
async fn oversized_responses_are_refused() {
    let server = MockServer::start().await;
    mount_big_job(&server).await;
    let config = Config {
        max_response_bytes: 1024,
        ..cfg(&server.uri(), 5.0)
    };
    let client = Client::connect(config).await.unwrap();
    let err = client.call("GetJob", &job("j1"), None).await.unwrap_err();
    assert!(matches!(err, Error::TooLarge(1024)), "got {err:?}");
}

/// Zero lifts the limit.
#[tokio::test]
async fn zero_max_response_bytes_means_no_limit() {
    let server = MockServer::start().await;
    mount_big_job(&server).await;
    let config = Config {
        max_response_bytes: 0,
        ..cfg(&server.uri(), 5.0)
    };
    let client = Client::connect(config).await.unwrap();
    client.call("GetJob", &job("j1"), None).await.unwrap();
}

/// A login and a 4 KiB `GET /jobs/j1`.
async fn mount_big_job(server: &MockServer) {
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .mount(server)
        .await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .respond_with(
            ResponseTemplate::new(200)
                .set_body_json(json!({ "id": "j1", "pad": "x".repeat(4096) })),
        )
        .mount(server)
        .await;
}
