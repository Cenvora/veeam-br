# veeam-br

A client for the Veeam Backup & Replication REST API. It has one Rust core and thin Python and Go wrappers.

> **Status: prototype (1.0.0-alpha.1).** It replaces the separate `veeam-br-python` and Go SDKs. See [DESIGN.md](DESIGN.md) for why and what changes.

| Language | Package | How it reaches the core |
|---|---|---|
| Rust | `veeam-br-core` (crate) | native |
| Python ≥3.10 | `veeam-br` (PyPI, abi3 wheel) | PyO3 extension module |
| Go ≥1.25 | `github.com/Cenvora/veeam-br/go/vbr` | C ABI library via purego (no cgo) |

Every operation in the VBR OpenAPI specs (API 1.2-rev1 through 1.3-rev3, 715 operations) is available in all three. Request parameters and responses are plain JSON, exactly as the server sends them.

## Python

```python
from veeam_br import VeeamClient, ApiError

async with await VeeamClient.connect("https://vbr:9419", user, password) as vbr:
    print(vbr.api_version)                       # negotiated, e.g. "1.3-rev3"
    jobs = await vbr.get_all_jobs_all(type_filter="Backup")   # *_all follows pages
    job = await vbr.get_job(jobs[0]["id"])
    try:
        await vbr.get_job("missing")
    except ApiError as e:
        print(e.status, e.code)                  # 404 NotFound
```

Method names and arguments are typed by a generated stub (`_api.pyi`), so editors complete them.

## Go

```go
c, err := vbr.Connect(ctx, vbr.Config{BaseURL: "https://vbr:9419", Username: u, Password: p})
if err != nil { return err }
defer c.Logout(ctx)

var job struct{ ID, Name string }
err = c.CallInto(ctx, vbr.OpGetJob, vbr.Params{"id": id}, nil, &job)
all, err := c.CallAll(ctx, vbr.OpGetAllJobs, vbr.Params{"typeFilter": "Backup"})
```

The Go package loads the core library at first use. It looks in `$VEEAM_BR_LIB`, then next to the executable, then on the system library path (`veeam_br.dll`, `libveeam_br.so` or `libveeam_br.dylib`).

## Adding a Veeam release (e.g. 13.3)

1. Save the server's `/swagger/v1.3-revN/swagger.json` as `specs/vbr_rest_1.3-revN.json`.
2. Run `python codegen/gen.py`. This regenerates the Rust operation table, the Python stub and the Go constants.
3. Run the tests (below), bump the version and tag. CI builds the wheels and native libraries.

Example: adding 1.3-rev3 to the 1.3-rev2 set added 187 operations. Every language picked them up from that one commit. Older builds keep working against newer servers, because the client negotiates the newest API version that both sides know.

## Development

```sh
cargo test -p veeam-br-core                    # Rust core and mock-server tests
cargo build --release -p veeam-br-py -p veeam-br-ffi
maturin develop && pytest python/tests         # Python
cd go && VEEAM_BR_LIB=../target/release/veeam_br.dll go test ./...   # Go
```

## License

Apache-2.0
