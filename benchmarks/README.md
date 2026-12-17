# Benchmarks: veeam-br 0.7.1 (pure Python) vs 1.0 (Rust core)

Both SDKs run against the same local mock VBR server (`mock_vbr.py`) with the API version pinned to 1.3-rev1, so the numbers measure what the SDK itself costs: startup, memory, CPU and per-call overhead. A real VBR server adds network and server time on top of both.

Each run is a fresh Python process. The workload logs in, then fetches the state of 200 jobs (`GET /api/v1/jobs/states`, about 105 KB of JSON, the call a Home Assistant integration polls) 200 times in sequence and 200 more times across 20 concurrent tasks.

Results (2026-12-17; Windows 11, AMD Ryzen 7 7800X3D, Python 3.13, `_core` release build):

Median of 7 fresh-process runs each; old dependency closure = 11 distributions.

| Metric | veeam-br 0.7.1 | veeam-br 1.0 (Rust core) | Change |
|---|---:|---:|---:|
| Install size, package + deps (MB) | 44.8 | 3.6 | 12.6x smaller |
| Installed files | 10,788 | 6 | 1798.0x smaller |
| Import time (ms) | 157 | 5 | 32.1x faster |
| Process start to first result (ms) | 2138 | 224 | 9.6x faster |
| RSS after import (MB) | 32.3 | 27.9 | 1.2x smaller |
| RSS after first call (MB) | 86.3 | 30.1 | 2.9x smaller |
| RSS after 400 calls (MB) | 87.9 | 42.8 | 2.1x smaller |
| Peak memory (MB) | 91.5 | 48.8 | 1.9x smaller |
| Latency p50, 200 job states (ms) | 2.54 | 1.40 | 1.8x faster |
| Latency p95 (ms) | 2.99 | 1.75 | 1.7x faster |
| Sequential calls/s | 380 | 693 | 1.8x faster |
| Concurrent calls/s (20 tasks) | 455 | 1715 | 3.8x faster |
| CPU per call (ms) | 2.23 | 1.29 | 1.7x faster |

- *Install size* counts the old SDK's whole dependency closure (httpx, attrs, dateutil and others) against the new package's single native module.
- *Import time* for 0.7.1 covers only `veeam_br.client`. Its versioned package (thousands of generated modules) loads on the first `connect`, which is why *process start to first result* is the fairer startup number.
- The new SDK returns plain `dict`/`list` values; 0.7.1 builds attrs model objects, which accounts for much of its CPU per call.

## Re-running

```sh
uv venv old && uv pip install -p old veeam-br==0.7.1 psutil
uv venv new && uv pip install -p new --pre veeam-br psutil   # or PYTHONPATH=python with a local _core build
python benchmarks/run.py old/Scripts/python.exe new/Scripts/python.exe <new PYTHONPATH or ""> \
    old/Lib/site-packages/veeam_br <path to the new veeam_br package> 7
```
