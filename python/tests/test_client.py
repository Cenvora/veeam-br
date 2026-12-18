"""The Python wrapper against a stdlib mock of the VBR REST API."""

from __future__ import annotations

import json
import threading
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, ClassVar
from urllib.parse import parse_qs, urlparse

import pytest
import veeam_br
from veeam_br import ApiError, ArgumentError, NotInVersionError, SessionError, VeeamClient, models

IDS = [f"00000000-0000-0000-0000-00000000000{i}" for i in range(5)]
JOBS: list[dict[str, Any]] = [
    {"id": job_id, "name": f"job {i}", "type": "VSphereBackup", "isDisabled": False} for i, job_id in enumerate(IDS)
]
J2 = IDS[2]
NEW = "00000000-0000-0000-0000-0000000000ee"
ODD = "00000000-0000-0000-0000-0000000000ff"  # a job whose JSON breaks the spec
ODD_JOB = {"id": ODD, "name": "odd", "type": "FutureJobType", "isDisabled": "sometimes", "extraField": 7}


REPOS = [
    {"id": IDS[0], "name": "local", "description": "", "type": "WinLocal"},
    {
        "id": IDS[1],
        "name": "s3",
        "description": "",
        "type": "SmartObjectS3",
        "bucket": {"bucketName": "vbr", "immutability": {"isEnabled": True, "daysCount": 30}},
    },
]
LICENSE = {
    "status": "Valid",
    "type": "Rental",
    "edition": "EnterprisePlus",
    "licensedTo": "Lab",
    "supportId": "1",
    "autoUpdateEnabled": False,
    "freeAgentInstanceConsumptionEnabled": True,
    "cloudConnect": "Disabled",
}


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
            self._send(201, {"id": NEW, **json.loads(body)})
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
        elif url.path == "/api/v1/backupInfrastructure/repositories":
            skip, limit = int(q.get("skip", 0)), int(q.get("limit", 200))
            page = REPOS[skip : skip + limit]
            self._send(
                200,
                {"data": page, "pagination": {"total": len(REPOS), "count": len(page), "skip": skip, "limit": limit}},
            )
        elif url.path == "/api/v1/license":
            self._send(200, LICENSE)
        elif url.path.startswith("/api/v1/jobs/"):
            job_id = url.path.rsplit("/", 1)[1]
            job = ODD_JOB if job_id == ODD else next((j for j in JOBS if j["id"] == job_id), None)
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
    vbr = VeeamClient(url, "svc", "pw", api_version=version)
    await vbr.connect()
    return vbr


def test_module_metadata():
    assert "1.3-rev3" in veeam_br.KNOWN_VERSIONS
    assert "get_all_jobs" in dir(VeeamClient("vbr", "u", "p"))
    with pytest.raises(ValueError, match=r"9\.9"):
        VeeamClient("vbr", "u", "p", api_version="9.9-rev0")


async def test_typed_model_and_positional_path_param(server):
    vbr = await connect(server)
    assert vbr.api_version == "1.3-rev3"
    job = await vbr.get_job(J2)
    assert isinstance(job, models.JobModel)
    assert job.id == uuid.UUID(J2)
    assert job.type_ is models.EJobType.VSPHEREBACKUP
    assert job.is_disabled is False
    assert job.to_dict() == JOBS[2]
    method, path, headers = Handler.log[-1]
    assert (method, path) == ("GET", f"/api/v1/jobs/{J2}")
    assert headers["x-api-version"] == "1.3-rev3"
    assert headers["authorization"] == "Bearer t1"


async def test_first_call_connects(server):
    vbr = VeeamClient(server, "svc", "pw", api_version="1.3-rev3")
    assert vbr.api_version == "1.3-rev3"
    job = await vbr.get_job(J2)
    assert job.name == "job 2"
    assert Handler.log[0][:2] == ("POST", "/api/oauth2/token")


async def test_paged_result_and_all_variant(server):
    vbr = await connect(server)
    page = await vbr.get_all_jobs(limit=2)
    assert isinstance(page, models.JobsResult)
    assert page.pagination is not None and page.data is not None
    assert page.pagination.total == len(JOBS)
    assert [str(j.id) for j in page.data] == IDS[:2]
    jobs = await vbr.get_all_jobs_all(name_filter="job*")
    assert all(isinstance(j, models.JobModel) for j in jobs)
    assert [str(j.id) for j in jobs] == IDS
    first = urlparse(Handler.log[2][1])
    assert parse_qs(first.query)["nameFilter"] == ["job*"]


async def test_body_as_model_or_dict(server):
    vbr = await connect(server)
    spec = models.JobSpec(name="nightly", type_=models.EJobType.VSPHEREBACKUP, isDisabled=True)
    created = await vbr.create_job(body=spec)
    assert isinstance(created, models.JobModel)
    assert created.to_dict() == {"id": NEW, "name": "nightly", "type": "VSphereBackup", "isDisabled": True}
    sent = await vbr.call_raw("create_job", body={"name": "raw", "type": "VSphereBackup"})
    assert sent == {"id": NEW, "name": "raw", "type": "VSphereBackup"}


async def test_values_off_spec_are_kept_or_dropped_with_a_warning(server):
    vbr = await connect(server)
    with pytest.warns(UserWarning, match=r"get_job: .*isDisabled"):
        job = await vbr.get_job(ODD)
    assert job.is_disabled is None  # "sometimes" is not a bool: dropped
    assert job.type_ == "FutureJobType"  # unknown enum values pass through
    assert str(job.type_) == "FutureJobType"
    assert job.additional_properties == {"extraField": 7}
    assert job["extraField"] == 7
    assert models.EJobType("vspherebackup") is models.EJobType.VSPHEREBACKUP


async def test_0x_call_styles(server):
    from veeam_br.v1_3_rev1.api.jobs import get_job  # ty: ignore[import-not-found]
    from veeam_br.v1_3_rev1.models import JobModel  # ty: ignore[import-not-found]
    from veeam_br.v1_3_rev1.types import UNSET  # ty: ignore[import-not-found]

    vbr = await connect(server)
    assert JobModel is models.JobModel
    assert not UNSET
    by_module = await vbr.call(get_job.asyncio, id=J2, client=object())
    by_name = await vbr.call("get_job", J2)
    by_namespace = await vbr.api("jobs").get_job(J2)
    assert by_module == by_name == by_namespace
    assert isinstance(by_module, JobModel)


def test_0x_module_paths():
    from veeam_br.client import VeeamClient as Client
    from veeam_br.exceptions import VeeamAuthenticationError, VeeamError, VeeamSessionError
    from veeam_br.versions import VERSION_TO_PACKAGE

    assert Client is VeeamClient
    assert VeeamAuthenticationError is veeam_br.AuthError
    assert VeeamSessionError is SessionError
    assert issubclass(VeeamSessionError, VeeamError)
    assert VERSION_TO_PACKAGE["1.3-rev1"] == "veeam_br.v1_3_rev1"


async def test_api_error_carries_status_and_code(server):
    vbr = await connect(server)
    missing = "00000000-0000-0000-0000-0000000000aa"
    with pytest.raises(ApiError) as exc:
        await vbr.get_job(missing)
    assert exc.value.status == 404
    assert exc.value.code == "NotFound"
    assert missing in str(exc.value)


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
        await vbr.get_job(J2)
    assert Handler.log[-1][:2] == ("POST", "/api/oauth2/logout")


async def test_detect_api_version(server):
    assert await veeam_br.detect_api_version(server) == "1.3-rev1"
    # Nothing listening: None, not an error.
    assert await veeam_br.detect_api_version("http://127.0.0.1:9", timeout=2) is None
    with pytest.raises(ArgumentError):
        await veeam_br.detect_api_version("ftp://vbr")


async def test_detect_takes_0x_arguments(server):
    from veeam_br import discovery

    # 0.x keywords: verify_ssl, versions, client (ignored); verify_tls is the 1.x alias.
    assert await discovery.detect_api_version(server, verify_ssl=False, client=object()) == "1.3-rev1"
    assert await discovery.detect_api_version(server, versions=["1.2-rev1", "junk"]) == "1.2-rev1"
    assert await discovery.detect_api_version(server, versions=["1.3-rev3"]) is None
    assert await discovery.detect_api_version(server, versions=["junk"]) is None
    assert await discovery.detect_api_version(server, verify_tls=False) == "1.3-rev1"
    assert discovery.newest_first(["1.2-rev1", "x", "1.10-rev0", "1.3-rev2"]) == ["1.10-rev0", "1.3-rev2", "1.2-rev1"]
    assert discovery.swagger_url("https://h:443/", "1.3-rev1") == "https://h:443/swagger/v1.3-rev1/swagger.json"
    assert discovery.DEFAULT_PORTS == (discovery.REST_PORT, discovery.LEGACY_REST_PORT) == (443, 9419)


async def test_detect_rest_api_none_and_endpoint_shape():
    assert await veeam_br.detect_rest_api("127.0.0.1", ports=[9], timeout=2) is None
    ep = veeam_br.RestApiEndpoint(443, "1.3-rev3")
    assert ep.base_url_suffix == ":443" and ep.port == 443
    with pytest.raises(ArgumentError):
        await veeam_br.detect_rest_api("vbr/x")


async def test_connect_detects_version(server):
    async with VeeamClient(server, "svc", "pw", timeout=5.5) as vbr:
        await vbr.connect()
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


async def test_0x_readme_snippets(server):
    """The 0.x README's examples, as written there."""
    from veeam_br.v1_3_rev1.models.e_repository_type import ERepositoryType  # ty: ignore[import-not-found]
    from veeam_br.v1_3_rev1.types import UNSET, Unset  # ty: ignore[import-not-found]

    async with VeeamClient(server, "u", "p", api_version="1.3-rev1", verify_ssl=False) as vc:
        await vc.connect()
        repos = await vc.call(vc.api("repositories").get_all_repositories)
        assert [r.name for r in repos.data] == ["local", "s3"]
        smart_s3 = [r for r in repos.data if r.type_ == ERepositoryType.SMARTOBJECTS3]
        assert len(smart_s3) == 1
        bucket = smart_s3[0].additional_properties.get("bucket", {})
        immutability = bucket.get("immutability", {})
        assert (bucket.get("bucketName"), immutability.get("daysCount"), immutability.get("isEnabled")) == (
            "vbr",
            30,
            True,
        )
        assert (await vc.call(vc.api("repositories.get_all_repositories"))).pagination.total == 2
        lic = await vc.call(vc.api("license_").get_installed_license)
        assert lic.licensed_to == "Lab"
        page = await vc.call(vc.api("repositories").get_all_repositories, limit=1, skip=1)
        assert [r.name for r in page.data] == ["s3"]
        assert repos.data[0].unique_id is UNSET
        assert isinstance(repos.data[0].unique_id, Unset)
        assert not isinstance(repos.data[0].name, Unset)
        await vc.close()
