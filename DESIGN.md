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
- **Generic JSON calls instead of generated models.** A call is `call(operation, params, body)` and returns the server's JSON. This is what keeps the package small and the 13.3 work to one file. Types come from generated stubs (Python: `_api.pyi` plus `models.pyi`, a `TypedDict` for every schema, merged across all spec versions) and constants (Go). The TypedDicts exist only for type checkers; `models.py` maps each name to `dict` or `str` at runtime, so importing them costs nothing.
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
- Go users need the native library. Options:
  - a release download (simplest), or
  - a `go:embed` of each platform's library, extracted on first use (zero setup, a bigger module).

  To decide before 1.0.
- `maturin` couldn't build a wheel on the prototype machine (its cargo metadata step fails to start cargo). The extension was built with `cargo build` and tested from the source tree. Wheels should be built in CI (`maturin-action`), which the release workflow needs anyway.
- Token refresh is implemented but only exercised by the mock tests, not by a real VBR server yet.

## Migration (breaking: 1.0)

- Responses are dicts and lists, not attrs model objects. Code like `job.name` becomes `job["name"]`. The stubs type them as `TypedDict`s (`veeam_br.models`), so a type checker still knows every key; dates, UUIDs and enums stay strings.
- Errors are raised (`ApiError`, `AuthError`, ...) instead of being returned as an error model, and there is no `UNSET`: a missing optional key is simply absent.
- Method names follow the spec's operationId in snake_case. The old `api.jobs.get_all_jobs.asyncio(client=...)` call becomes `await vbr.get_all_jobs(...)`.
- The Home Assistant integrations must pin `veeam-br>=1.0,<2` and update their coordinator code in the same release.

## Repositories

The plan is to reuse the original names for the unified SDKs (`Cenvora/veeam-br`, later `Cenvora/veeam-spc` built the same way). The existing language-specific repos keep their `-python` and `-go` names and are archived once 1.0 ships. The PyPI package keeps the name `veeam-br`.
