"""The Python wrapper against a stdlib mock of the VBR REST API."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, ClassVar
from urllib.parse import parse_qs, urlparse

import pytest
import veeam_br
from veeam_br import ApiError, ArgumentError, NotInVersionError, SessionError, VeeamClient

JOBS = [{"id": f"j{i}", "name": f"job {i}"} for i in range(5)]


class Handler(BaseHTTPRequestHandler):
    log: ClassVar[list[tuple[str, str, dict]]] = []

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002  # keep pytest output quiet
        pass

    def _send(self, status: int, body: object | None = None) -> None:
        data = b"" if body is None else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode()
        self.log.append(("POST", self.path, dict(self.headers)))
        if self.path == "/api/oauth2/token":
            self._send(200, {"access_token": "t1", "refresh_token": "r1", "expires_in": 3600})
        elif self.path == "/api/oauth2/logout":
            self._send(204)
        elif self.path == "/api/v1/jobs":
            self._send(201, {"id": "new", **json.loads(body)})
        else:
            self._send(404, {"errorCode": "NotFound", "message": "no route"})

    def do_GET(self) -> None:
        url = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        self.log.append(("GET", self.path, dict(self.headers)))
        if url.path in ("/swagger/v1.2-rev1/swagger.json", "/swagger/v1.3-rev1/swagger.json"):
            self._send(200, {})
        elif url.path == "/api/v1/jobs/revoked":
            self._send(401, {"errorCode": "Unauthorized", "message": "session revoked"})
        elif url.path == "/api/v1/jobs":
            skip, limit = int(q.get("skip", 0)), int(q.get("limit", 200))
            page = JOBS[skip : skip + min(limit, 2)]  # server caps pages at 2
            self._send(
                200,
                {"data": page, "pagination": {"total": len(JOBS), "count": len(page), "skip": skip, "limit": limit}},
            )
        elif url.path.startswith("/api/v1/jobs/"):
            job_id = url.path.rsplit("/", 1)[1]
            job = next((j for j in JOBS if j["id"] == job_id), None)
            if job:
                self._send(200, job)
            else:
                self._send(404, {"errorCode": "NotFound", "message": f"job {job_id} not found"})
        else:
            self._send(404, {"errorCode": "NotFound", "message": "no route"})


@pytest.fixture
def server():
    Handler.log = []
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{httpd.server_port}"
    httpd.shutdown()


async def connect(url: str, version: str = "1.3-rev3") -> VeeamClient:
    return await VeeamClient.connect(url, "svc", "pw", api_version=version)


def test_module_metadata():
    assert "1.3-rev3" in veeam_br.KNOWN_VERSIONS
    assert "get_all_jobs" in dir(VeeamClient.__new__(VeeamClient))


async def test_snake_case_methods_and_positional_path_param(server):
    vbr = await connect(server)
    assert vbr.api_version == "1.3-rev3"
    job = await vbr.get_job("j2")
    assert job == {"id": "j2", "name": "job 2"}
    method, path, headers = Handler.log[-1]
    assert (method, path) == ("GET", "/api/v1/jobs/j2")
    assert headers["x-api-version"] == "1.3-rev3"
    assert headers["authorization"] == "Bearer t1"


async def test_all_variant_follows_pagination(server):
    vbr = await connect(server)
    jobs = await vbr.get_all_jobs_all(name_filter="job*")
    assert [j["id"] for j in jobs] == [j["id"] for j in JOBS]
    first = urlparse(Handler.log[1][1])
    assert parse_qs(first.query)["nameFilter"] == ["job*"]


async def test_body_keyword(server):
    vbr = await connect(server)
    created = await vbr.create_job(body={"name": "nightly", "type": "Backup"})
    assert created == {"id": "new", "name": "nightly", "type": "Backup"}


async def test_api_error_carries_status_and_code(server):
    vbr = await connect(server)
    with pytest.raises(ApiError) as exc:
        await vbr.get_job("nope")
    assert exc.value.status == 404
    assert exc.value.code == "NotFound"
    assert "nope" in str(exc.value)


async def test_param_newer_than_server_version(server):
    vbr = await connect(server, "1.3-rev1")
    calls = len(Handler.log)
    with pytest.raises(NotInVersionError):
        await vbr.get_all_jobs(repository_id_filter="r1")
    assert len(Handler.log) == calls  # refused before any request


async def test_argument_errors(server):
    vbr = await connect(server)
    with pytest.raises(ArgumentError):
        await vbr.get_job()  # ty: ignore[missing-argument]
    with pytest.raises(ArgumentError):
        await vbr.get_job("a", "b")  # ty: ignore[too-many-positional-arguments]
    with pytest.raises(AttributeError):
        vbr.not_an_operation  # noqa: B018


async def test_context_manager_logs_out(server):
    async with await connect(server) as vbr:
        await vbr.get_job("j0")
    assert Handler.log[-1][:2] == ("POST", "/api/oauth2/logout")


async def test_detect_api_version(server):
    assert await veeam_br.detect_api_version(server) == "1.3-rev1"
    # Nothing listening: None, not an error.
    assert await veeam_br.detect_api_version("http://127.0.0.1:9", timeout=2) is None
    with pytest.raises(ArgumentError):
        await veeam_br.detect_api_version("ftp://vbr")


async def test_detect_rest_api_none_and_endpoint_shape():
    assert await veeam_br.detect_rest_api("127.0.0.1", ports=[9], timeout=2) is None
    ep = veeam_br.RestApiEndpoint(443, "1.3-rev3")
    assert ep.base_url_suffix == ":443" and ep.port == 443
    with pytest.raises(ArgumentError):
        await veeam_br.detect_rest_api("vbr/x")


async def test_connect_detects_version(server):
    async with await VeeamClient.connect(server, "svc", "pw", timeout=5.5) as vbr:
        assert vbr.api_version == "1.3-rev1"


async def test_second_401_is_session_error(server):
    vbr = await connect(server)
    with pytest.raises(SessionError) as exc:
        await vbr.get_job("revoked")
    assert isinstance(exc.value, PermissionError)
    assert exc.value.status == 401
    assert issubclass(veeam_br.AuthError, PermissionError)


def test_supports_tracks_operation_and_parameter_versions():
    assert veeam_br.supports("1.3-rev2", "apply_backup_layout", "disk_management_session_id")
    assert not veeam_br.supports("1.3-rev1", "apply_backup_layout", "disk_management_session_id")
    assert not veeam_br.supports("1.3-rev1", "no_such_operation")
    assert not veeam_br.supports("not a version", "apply_backup_layout")


def test_supports_keeps_newest_operations_on_newer_servers():
    assert veeam_br.supports("1.3-rev9", "apply_backup_layout", "disk_management_session_id")
    assert not veeam_br.supports("1.3-rev9", "browse_entra_id_tenant_restore_sessions")
