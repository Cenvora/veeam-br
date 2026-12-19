<h1 align="center">
<br>
<img src="https://raw.githubusercontent.com/Cenvora/veeam-br/main/media/Veeam_logo_2024_RGB_main_20.png"
     alt="Veeam Logo"
     height="100">
<br>
<br>
Veeam Backup & Replication API Client
</h1>

<h4 align="center">
One Rust core with Python and Go wrappers for the Veeam Backup & Replication REST API
</h4>

<!-- Summary -->
This project is an independent, open source client for the Veeam Backup & Replication <a href="https://helpcenter.veeam.com/references/vbr/13/rest/1.3-rev1/tag/SectionAbout">REST API</a>. It is not affiliated with, endorsed by, or sponsored by Veeam Software.
<!-- Summary -->

> **1.1.** This repository replaces [veeam-br-python](https://github.com/Cenvora/veeam-br-python) and the separate Go SDK. The PyPI package keeps the name `veeam-br`, and 1.1 keeps the 0.x models and imports. [DESIGN.md](DESIGN.md) explains the design and lists what changed from 0.x.

## Why one core

The HTTP client, login, token refresh, version negotiation and pagination are written once, in Rust. Each language wrapper is a thin layer over that core, so a new Veeam release means one change in one repository instead of one per language.

| | veeam-br 0.7 (Python) | veeam-br 1.1 |
| --- | --- | --- |
| Wheel | 44.7 MB, 10,545 files | about 1.9 MB, 20 files |
| API versions | one generated package per version | one operation table for all versions |
| Languages | Python | Python, Go, Rust |

| Language | Package | How it reaches the core |
| --- | --- | --- |
| Python ≥3.10 | `veeam-br` on PyPI (abi3 wheel) | PyO3 extension module |
| Go ≥1.25 | `github.com/Cenvora/veeam-br/go/vbr` | C ABI library loaded with purego (no cgo) |
| Rust | `veeam-br-core` crate | native |

## Supported Versions

<table>
  <tr><th>VBR Version</th><th>API Version</th><th>Supported</th></tr>
  <tr><td>13.2.0.193</td><td>1.3-rev3</td><td>&#9989;</td></tr>
  <tr><td>13.1.0.411</td><td>1.3-rev2</td><td>&#9989;</td></tr>
  <tr><td>13.0.1.180</td><td>1.3-rev1</td><td>&#9989;</td></tr>
  <tr><td>13.0.0.4967</td><td>1.3-rev0</td><td>&#9989;</td></tr>
  <tr><td>12.3.1.1139</td><td>1.2-rev1</td><td>&#9989;</td></tr>
  <tr><td>&lt; 12.3.1.1139</td><td>&lt; 1.2-rev1</td><td>&#10060;</td></tr>
</table>

All 715 operations across these versions are available in every language. Each operation and query parameter records which API versions have it. If the connected server's version can't serve a call, the client refuses it with a clear error instead of sending it and getting an HTTP 400.

## How to support new API versions

No local tooling is needed:

1. Download the new spec from a VBR server: `https://<server>/swagger/v1.3-revN/swagger.json`.
2. On GitHub, open the `specs/` folder and choose **Add file → Upload files**. Upload the spec as `vbr_rest_1.3-revN.json`, then pick **Create a new branch and start a pull request**.
3. The *Regenerate* workflow runs the code generator and commits the regenerated Rust, Python and Go files to your pull request. CI then builds and tests all three languages.
4. Add the release to the table above, merge, and publish a GitHub release. The release workflow builds the wheels and native libraries and publishes them to PyPI.

To do it locally instead, put the spec in `specs/`, run `python codegen/gen.py` (standard library only), and commit the result.

## Install

### From PyPI
```sh
pip install veeam-br
```

### Go
```sh
go get github.com/Cenvora/veeam-br/go@latest
```
Download the native library for your platform from the [releases page](https://github.com/Cenvora/veeam-br/releases). The Go package looks for it in `$VEEAM_BR_LIB`, then next to the executable, then on the system library path. The file is `veeam_br.dll`, `libveeam_br.so` or `libveeam_br.dylib`, depending on the platform.

### From Source
```sh
git clone https://github.com/Cenvora/veeam-br.git
cd veeam-br
pip install maturin
maturin develop            # builds the Rust core and installs the Python package
```

## Usage

### Python

#### Create a client and connect
The client keeps the 0.x API: build it, then `connect()` (or let the first call connect).

```python
import asyncio
from veeam_br import VeeamClient


async def main():
    vbr = VeeamClient(
        "https://vbr.example.com:443",
        "administrator",
        "SuperSecretPassword",
        verify_ssl=False,  # VBR ships a self-signed certificate
    )
    await vbr.connect()
    print(vbr.api_version)  # negotiated, e.g. "1.3-rev3"

    # use the client...

    await vbr.close()


asyncio.run(main())
```

`VeeamClient` is also an async context manager that logs out on exit:

```python
async with VeeamClient(base_url, username, password) as vbr:
    ...
```

If you leave `api_version` unset, the client picks the newest version that both the server and this library speak. Pass `api_version="1.3-rev1"` to pin one. `verify_ssl` takes `True`, `False`, a CA bundle path or an `ssl.SSLContext`, as in 0.x; `ca_pem="-----BEGIN CERTIFICATE-----..."` trusts a certificate given as text. Redirects are refused by default (`follow_redirects=True` allows them for a server you trust), and each response body is capped at 16 MiB (`max_response_bytes=0` lifts the cap). The Go client has the same two settings, `FollowRedirects` and `MaxResponseBytes`.

#### Timeouts
Every request times out after 30 seconds by default. Pass `timeout=` in seconds to change it.

#### Detect the API version and port

The REST API has no endpoint that reports its supported versions. A server does publish one Swagger document per version it serves, and `detect_api_version` probes those documents. It needs no credentials. It returns the newest version both sides speak, or `None` if no document answered:

```python
from veeam_br import detect_api_version, detect_rest_api

api_version = await detect_api_version("https://vbr.example.com:443", verify_ssl=False)
```

If you don't know the port either, `detect_rest_api` finds both at once. VBR 13.1 serves the REST API on 443. Port 9419 still answers on 13.1 and is the only port on older releases, but Veeam has said it will be removed. Ports are tried in order of preference, 443 first:

```python
endpoint = await detect_rest_api("vbr.example.com", verify_ssl=False)
if endpoint:
    print(endpoint.port, endpoint.api_version)  # e.g. 443 1.3-rev2
    base_url = f"https://vbr.example.com{endpoint.base_url_suffix}"
```

Detect once and store the result rather than detecting on every start. Otherwise a server upgrade would move you onto a newer revision without warning.

#### Call an API endpoint
Every operation is a method named after its operation ID in snake_case. Path parameters can be positional, and everything else is a keyword argument. Results are Pydantic models from `veeam_br.models`, with the same class, field and enum names as 0.x:

```python
from veeam_br import models

job = await vbr.get_job("6f2c7b1e-...")  # models.JobModel
print(job.name, job.type_, job.is_disabled)  # snake_case fields; UUIDs, datetimes and enums are parsed
await vbr.start_job(job.id, body=models.JobStartSpec(perform_active_full=False))
await vbr.start_job(job.id, body={"performActiveFull": False})  # dicts work too
```

Models accept and keep fields the spec doesn't list (`job.additional_properties`, `job["newField"]`), and enums accept values the spec doesn't list yet, so a newer server doesn't break parsing. If the server sends a value that contradicts the spec (a string where the spec says a number, say), that value is dropped to `None` with a warning instead of failing the whole call. `to_dict()` and `from_dict()` convert to and from the server's camelCase JSON. To skip the models, `call_raw("get_job", {"id": ...})` and `call_all_raw(...)` return plain JSON.

Code written for 0.x keeps working: `from veeam_br.v1_3_rev1.models import JobModel`, `from veeam_br.v1_3_rev1.api.jobs import get_all_jobs` with `await vbr.call(get_all_jobs.asyncio, ...)`, `vbr.api("jobs")`, and the `VeeamAuthenticationError`/`VeeamSessionError` names all resolve to the new classes. The one difference: a failed call raises (see Errors below) instead of returning an `Error` model.

#### Pagination
Every paginated operation has an `_all` twin that follows the pages for you:

```python
jobs = await vbr.get_all_jobs_all(type_filter="Backup")
```

#### Errors
The client handles authentication for you:

- An expired token is refreshed once, even when several calls need it at the same time.
- If the server refuses the refresh, the client falls back to the password login.
- A call that hits a revoked session is retried once after a fresh login.

| Exception | Meaning | What to do |
| --- | --- | --- |
| `veeam_br.AuthError` | The server refused the username or password. | Ask for new credentials. |
| `veeam_br.SessionError` | The server rejected the session even after a fresh login. | Retry later; it isn't a credentials problem. |
| `veeam_br.ApiError` | The server returned an error. `.status` holds the HTTP status and `.code` holds Veeam's `errorCode`. | Depends on the call. |
| `veeam_br.NotInVersionError` | The operation or parameter needs a newer API version than the server has. | Upgrade VBR or skip the feature. |
| `veeam_br.TransportError` | The server couldn't be reached, or the request timed out. | Treat as transient. |

All of them subclass `veeam_br.VeeamError`. `AuthError` and `SessionError` also subclass `PermissionError`, so code that catches `PermissionError` keeps working.

### Go

```go
c, err := vbr.Connect(ctx, vbr.Config{
    BaseURL:            "https://vbr.example.com:443",
    Username:           "administrator",
    Password:           "SuperSecretPassword",
    InsecureSkipVerify: true, // VBR ships a self-signed certificate
})
if err != nil {
    return err
}
defer c.Logout(ctx)

// One typed method per operation, returning structs from the vbr/models package.
job, err := c.GetJob(ctx, id) // *models.JobModel
fmt.Println(*job.Name, *job.Type)

// Optional query parameters go in a <Name>Params struct; vbr.Ptr fills pointer fields.
page, err := c.GetAllJobs(ctx, &vbr.GetAllJobsParams{TypeFilter: vbr.Ptr(models.EJobTypeBackup)})

// <Name>All follows the pagination for you and returns every item.
jobs, err := c.GetAllJobsAll(ctx, nil) // []models.JobModel

// Request bodies are model structs too.
_, err = c.CreateJob(ctx, &models.JobSpec{Name: vbr.Ptr("Nightly"), Type: vbr.Ptr(models.EJobTypeBackup)})

// Find the port and API version without credentials (nil ports means 443, then 9419).
endpoint, err := vbr.DetectRESTAPI(ctx, "vbr.example.com", nil, vbr.ProbeOptions{InsecureSkipVerify: true})
```

Each method's doc comment names the HTTP route and the first API version that has it; calling it against an older server returns a `not_in_version` error.

Fields are pointers, so a field the server left out is `nil`. Date-time fields are `models.Time`, which embeds `time.Time`, reads timestamps with or without a zone, and keeps text it can't parse in `Raw`. When a server sends a value of the wrong type for a field (VBR doesn't always match its own spec), the call still succeeds: that field is left zero and `Config.OnSpecMismatch` is called, or a warning is logged with `log/slog` if it's nil.

The structs hold only the fields the spec declares for that model, and unknown fields are dropped. Some responses carry more than their declared model (`GetJob` is declared as `JobModel`, but a backup job also has storage and schedule settings). To read those, decode into the richer model, or use the untyped calls, which take the same operations:

```go
var full models.BackupJobModel
err = c.CallInto(ctx, vbr.OpGetJob, vbr.Params{"id": id}, nil, &full)

raw, err := c.Call(ctx, vbr.OpGetJob, vbr.Params{"id": id}, nil)  // json.RawMessage
items, err := c.CallAll(ctx, vbr.OpGetAllJobs, vbr.Params{"typeFilter": "Backup"})
```

Errors are `*vbr.Error` values. Each has a `Kind`: `api`, `auth`, `session`, `not_in_version`, `unsupported`, `transport` or `argument`. API errors also carry `Status` and `Code`.

## Development

```sh
cargo test --workspace                       # Rust core, with a mock VBR server
cargo build --release -p veeam-br-ffi
maturin develop && pytest python/tests       # Python
ruff format --check . && ruff check . && ty check   # Python lint and types
cd go && VEEAM_BR_LIB=../target/release/libveeam_br.so go test ./...   # Go
```

## Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes, with tests
4. Submit a pull request

## 🤝 Core Contributors
This project is made possible thanks to the efforts of:

- [Jonah May](https://github.com/JonahMMay)
- [Maurice Kevenaar](https://github.com/mkevenaar)

We’re grateful for their continued support and contributions.

## License

Apache-2.0
