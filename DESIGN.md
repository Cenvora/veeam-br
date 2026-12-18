# Design

## Why one Rust core

The old SDKs were generated separately for each language and API version.

- The Python wheel `veeam_br` 0.7.1 is 44.7 MB and holds 10,545 files. `veeam_spc` 0.5.0 is 79.4 MB.
- Every Veeam release meant regenerating, fixing and releasing each repo.

Here, auth, version negotiation, pagination, error mapping and the operation table live once in Rust. The wrappers only translate types.

| | Old Python wheel | This prototype |
|---|---|---|
| Native code | none (all generated Python) | 3.4 MB extension, 1.5 MB compressed |
| Files | 10,545 | 5 |
| Go side | separate SDK | 3.1 MB library (1.4 MB compressed) and about 250 lines of Go |

## Layout

```
specs/                      vbr_rest_<version>.json, one per API revision
codegen/gen.py              merges the specs and writes the three generated files (stdlib only)
crates/veeam-br-core        Rust client: Config, Client::{connect, call, call_all, logout}
  src/generated.rs          operation table (method, path, params, first/last API version)
crates/veeam-br-py          PyO3 module veeam_br._core (abi3-py310, async through pyo3-async-runtimes)
crates/veeam-br-ffi         cdylib "veeam_br": a C ABI that passes JSON envelopes, used by Go
python/veeam_br             VeeamClient (dynamic snake_case methods), _api.pyi and models.pyi (generated types)
go/vbr                      Client over purego; operations.go (generated Op* constants)
```

## Key decisions

- **One merged operation table, not one client per version.** Each operation records the API versions that have it, and each query parameter records the version that added it. When a call names an operation or parameter the connected server doesn't support, it fails with `NotInVersion` before any request is sent.
- **Generic calls, generated models.** Every operation goes through one generic `call(operation, params, body)` in the Rust core, which returns the server's JSON bytes untouched. The wrappers decode them straight into generated types: Pydantic v2 models in Python (`veeam_br.models`, built on first use from compact tables in `_model_specs.py`, with the 0.x class, field and enum names) and structs in Go (`go/vbr/models`). One set of models covers all spec versions. A value that contradicts the spec is dropped to `None`/zero with a warning instead of failing the call.
- **Version negotiation.** If `api_version` isn't set, the client probes the server's swagger endpoints and picks the newest version that both sides know.
- **Errors.** Five categories, identical in all three languages:
  - `Api` (with status and Veeam `errorCode`)
  - `Auth`
  - `NotInVersion`
  - `Unsupported`
  - `Transport`

  Argument errors come from the wrappers.
- **TLS.** rustls on the ring backend; a custom CA can be passed as PEM. `verify_tls=false` exists for lab servers.
- **Go without cgo.** purego loads the library at runtime, so `go build` needs no C toolchain and cross-compiles normally.

## Limits of the prototype

- Binary and multipart operations (file downloads and uploads) return `Unsupported`.
- A Go `context` is checked before a call but does not cancel a request already in flight.
- Go users need the native library, which each GitHub release attaches per platform. A `go:embed` of every platform's library (zero setup, a bigger module) is still an option for later.
- Token refresh is implemented but only exercised by the mock tests, not by a real VBR server yet.

## Migration from 0.x (1.1)

- Responses are Pydantic models with the 0.x names, so `job.name`, `models.JobModel` and `EJobType.VSPHEREBACKUP` keep working. The 0.x import paths (`veeam_br.v1_3_rev1.models`, `...api.jobs`, `types.UNSET`) resolve to the same classes. `UNSET` is now `None`.
- Errors are raised (`ApiError`, `AuthError`, ...) instead of being returned as an error model. `VeeamAuthenticationError` and `VeeamSessionError` still resolve.
- Methods are named after the spec's operationId in snake_case: `await vbr.get_all_jobs(...)`. The 0.x `get_all_jobs.asyncio(client=...)` modules still work through `vbr.call(...)`.
- 1.0.0 to 1.0.3 returned plain dicts. They are yanked on PyPI and retracted for Go; move straight to 1.1.
