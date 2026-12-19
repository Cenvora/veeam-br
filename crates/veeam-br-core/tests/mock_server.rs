//! Integration tests for `veeam_br_core` against a mocked Veeam REST API.
//!
//! Assumption: `Config::base_url` is a `String` (no `Default` impl, so it is built by hand).

use serde_json::{Map, Value, json};
use veeam_br_core::{Client, Config, Error};
use wiremock::matchers::{body_string_contains, header, method, path, query_param};
use wiremock::{Mock, MockServer, ResponseTemplate};

fn cfg(uri: &str, version: Option<&str>) -> Config {
    Config {
        base_url: uri.to_string(),
        username: "svc_account".to_string(),
        password: "s3cret".to_string(),
        api_version: version.map(str::to_string),
        verify_tls: false,
        ca_pem: None,
        timeout_secs: 30.0,
        follow_redirects: false,
        max_response_bytes: veeam_br_core::DEFAULT_MAX_RESPONSE_BYTES,
    }
}

fn params(pairs: &[(&str, Value)]) -> Map<String, Value> {
    pairs
        .iter()
        .map(|(name, value)| ((*name).to_string(), value.clone()))
        .collect()
}

/// Every request the client makes starts with a token grant.
async fn mount_token(server: &MockServer, token: &str) {
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({
            "access_token": token,
            "refresh_token": "r1",
            "expires_in": 3600
        })))
        .expect(1..)
        .mount(server)
        .await;
}

#[tokio::test]
async fn connect_detects_newest_version() {
    let server = MockServer::start().await;

    // 1.2-rev1 .. 1.3-rev1 answer, 1.3-rev2 and 1.3-rev3 do not exist.
    for (swagger_path, status) in [
        ("/swagger/v1.2-rev1/swagger.json", 200u16),
        ("/swagger/v1.3-rev0/swagger.json", 200),
        ("/swagger/v1.3-rev1/swagger.json", 200),
        ("/swagger/v1.3-rev2/swagger.json", 404),
        ("/swagger/v1.3-rev3/swagger.json", 404),
    ] {
        Mock::given(method("GET"))
            .and(path(swagger_path))
            .respond_with(ResponseTemplate::new(status).set_body_json(json!({
                "swagger": "2.0",
                "info": { "title": "Veeam Backup & Replication REST API", "version": swagger_path }
            })))
            .expect(..=1)
            .mount(&server)
            .await;
    }

    mount_token(&server, "t1").await;

    let client = Client::connect(cfg(&server.uri(), None)).await.unwrap();
    assert_eq!(client.api_version().to_string(), "1.3-rev1");
}

#[tokio::test]
async fn call_sends_version_and_bearer() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/a%20b%2Fc"))
        .and(header("x-api-version", "1.3-rev3"))
        .and(header("authorization", "Bearer t1"))
        .respond_with(
            ResponseTemplate::new(200).set_body_json(json!({ "id": "a b/c", "name": "nightly" })),
        )
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    let job = client
        .call("GetJob", &params(&[("id", json!("a b/c"))]), None)
        .await
        .unwrap();
    assert_eq!(job["id"], json!("a b/c"));
    assert_eq!(job["name"], json!("nightly"));
}

#[tokio::test]
async fn snake_case_names_work() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    Mock::given(method("GET"))
        .and(path("/api/v1/jobs"))
        .and(query_param("nameFilter", "x"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({
            "data": [{ "id": "job-1", "name": "x" }],
            "pagination": { "total": 1, "count": 1, "skip": 0, "limit": 100 }
        })))
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    let res = client
        .call(
            "get_all_jobs",
            &params(&[("name_filter", json!("x"))]),
            None,
        )
        .await
        .unwrap();
    assert!(res.to_string().contains("job-1"), "unexpected body: {res}");
}

#[tokio::test]
async fn param_not_in_version() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    // No /api/v1/jobs mock is mounted: the client must refuse before talking to the server.
    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev1")))
        .await
        .unwrap();
    let err = client
        .call(
            "GetAllJobs",
            &params(&[("repositoryIdFilter", json!("repo-1"))]),
            None,
        )
        .await
        .unwrap_err();
    assert!(matches!(err, Error::NotInVersion { .. }), "got {err:?}");
}

#[tokio::test]
async fn unknown_op_and_param() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();

    let err = client.call("Nope", &Map::new(), None).await.unwrap_err();
    assert!(matches!(err, Error::UnknownOperation(_)), "got {err:?}");

    let err = client
        .call("GetAllJobs", &params(&[("bogus", json!(1))]), None)
        .await
        .unwrap_err();
    assert!(matches!(err, Error::UnknownParam { .. }), "got {err:?}");
}

#[tokio::test]
async fn missing_path_and_body() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();

    let err = client.call("GetJob", &Map::new(), None).await.unwrap_err();
    assert!(matches!(err, Error::MissingArgument { .. }), "got {err:?}");

    let err = client
        .call("CreateJob", &Map::new(), None)
        .await
        .unwrap_err();
    assert!(matches!(err, Error::MissingArgument { .. }), "got {err:?}");
}

#[tokio::test]
async fn api_error_parsed() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/missing"))
        .respond_with(ResponseTemplate::new(404).set_body_json(json!({
            "errorCode": "NotFound",
            "message": "gone"
        })))
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    let err = client
        .call("GetJob", &params(&[("id", json!("missing"))]), None)
        .await
        .unwrap_err();

    match err {
        Error::Api {
            status,
            code,
            message,
        } => {
            assert_eq!(code, "NotFound");
            assert_eq!(status, 404);
            assert_eq!(message, "gone");
        }
        other => panic!("expected Error::Api, got {other:?}"),
    }
}

#[tokio::test]
async fn call_all_paginates() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    for (skip, page) in [
        (
            "0",
            json!({
                "data": [{ "id": "p1" }, { "id": "p2" }],
                "pagination": { "total": 5, "count": 2, "skip": 0, "limit": 2 }
            }),
        ),
        (
            "2",
            json!({
                "data": [{ "id": "p3" }, { "id": "p4" }],
                "pagination": { "total": 5, "count": 2, "skip": 2, "limit": 2 }
            }),
        ),
        (
            "4",
            json!({
                "data": [{ "id": "p5" }],
                "pagination": { "total": 5, "count": 1, "skip": 4, "limit": 2 }
            }),
        ),
    ] {
        Mock::given(method("GET"))
            .and(path("/api/v1/jobs"))
            .and(query_param("skip", skip))
            .respond_with(ResponseTemplate::new(200).set_body_json(page))
            .expect(1)
            .mount(&server)
            .await;
    }

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    let items = client
        .call_all("GetAllJobs", &params(&[("limit", json!(2))]))
        .await
        .unwrap();

    assert_eq!(items.len(), 5);
    assert_eq!(items[0]["id"], json!("p1"));
    assert_eq!(items[4]["id"], json!("p5"));
}

#[tokio::test]
async fn retry_on_401_refreshes() {
    let server = MockServer::start().await;

    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .and(body_string_contains("grant_type=password"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({
            "access_token": "t1",
            "refresh_token": "r1",
            "expires_in": 3600
        })))
        .expect(1)
        .mount(&server)
        .await;

    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .and(body_string_contains("grant_type=refresh_token"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({
            "access_token": "t2",
            "refresh_token": "r2",
            "expires_in": 3600
        })))
        .expect(1)
        .mount(&server)
        .await;

    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .and(header("authorization", "Bearer t1"))
        .respond_with(ResponseTemplate::new(401).set_body_json(json!({
            "errorCode": "Unauthorized",
            "message": "token expired"
        })))
        .up_to_n_times(1)
        .mount(&server)
        .await;

    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .and(header("authorization", "Bearer t2"))
        .respond_with(
            ResponseTemplate::new(200).set_body_json(json!({ "id": "j1", "name": "nightly" })),
        )
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    let job = client
        .call("GetJob", &params(&[("id", json!("j1"))]), None)
        .await
        .unwrap();
    assert_eq!(job["id"], json!("j1"));
}

#[tokio::test]
async fn second_401_is_session_error() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .respond_with(ResponseTemplate::new(401).set_body_json(json!({
            "errorCode": "Unauthorized",
            "message": "session revoked"
        })))
        .expect(2)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    let err = client
        .call("GetJob", &params(&[("id", json!("j1"))]), None)
        .await
        .unwrap_err();
    assert!(
        matches!(&err, Error::Session { message } if message == "session revoked"),
        "got {err:?}"
    );
    assert_eq!(err.status(), Some(401));
}

#[tokio::test]
async fn bad_password_is_auth_error() {
    let server = MockServer::start().await;

    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .respond_with(ResponseTemplate::new(400).set_body_json(json!({
            "error": "invalid_grant",
            "error_description": "bad"
        })))
        .expect(1)
        .mount(&server)
        .await;

    let err = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap_err();
    assert!(
        matches!(err, Error::Auth { status: 400, .. }),
        "got {err:?}"
    );
}

#[tokio::test]
async fn logout_posts() {
    let server = MockServer::start().await;
    mount_token(&server, "t1").await;

    Mock::given(method("POST"))
        .and(path("/api/oauth2/logout"))
        .and(header("authorization", "Bearer t1"))
        .respond_with(ResponseTemplate::new(204))
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    client.logout().await.unwrap();
}

fn token_body(access: &str, refresh: &str) -> Value {
    json!({ "access_token": access, "refresh_token": refresh, "expires_in": 3600 })
}

/// A refresh token VBR no longer knows (after a restart, say) falls back to the password,
/// and is not offered again.
#[tokio::test]
async fn refused_refresh_falls_back_to_the_password() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .and(body_string_contains("grant_type=password"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .up_to_n_times(1)
        .mount(&server)
        .await;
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
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t2", "r2")))
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .and(header("authorization", "Bearer t1"))
        .respond_with(ResponseTemplate::new(401))
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .and(header("authorization", "Bearer t2"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({ "id": "j1" })))
        .expect(2)
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    for _ in 0..2 {
        let job = client
            .call("GetJob", &params(&[("id", json!("j1"))]), None)
            .await
            .unwrap();
        assert_eq!(job["id"], json!("j1"));
    }
}

/// A failed login is not retried by every queued call, and a server error at login is
/// not reported as bad credentials.
#[tokio::test]
async fn failed_login_pauses_further_token_posts() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .respond_with(ResponseTemplate::new(200).set_body_json(token_body("t1", "r1")))
        .up_to_n_times(1)
        .mount(&server)
        .await;
    Mock::given(method("POST"))
        .and(path("/api/oauth2/token"))
        .respond_with(ResponseTemplate::new(503))
        // The refresh grant only: a server error neither falls back to the password
        // nor lets the next four calls post again inside the cooldown.
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path("/api/v1/jobs/j1"))
        .respond_with(ResponseTemplate::new(401))
        .mount(&server)
        .await;

    let client = Client::connect(cfg(&server.uri(), Some("1.3-rev3")))
        .await
        .unwrap();
    for _ in 0..5 {
        let err = client
            .call("GetJob", &params(&[("id", json!("j1"))]), None)
            .await
            .unwrap_err();
        assert!(!matches!(err, Error::Auth { .. }), "{err}");
    }
}
