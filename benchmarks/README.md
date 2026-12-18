# Benchmarks: veeam-br 0.7.1 (pure Python) vs 1.1 (Rust core)

Both SDKs run against the same local mock VBR server (`mock_vbr.py`) with the API version pinned to 1.3-rev1, so the numbers measure what the SDK itself costs: startup, memory, CPU and per-call overhead. A real VBR server adds network and server time on top of both.

Each run is a fresh Python process. The workload logs in, then fetches the state of 200 jobs (`GET /api/v1/jobs/states`, about 105 KB of JSON, the call a Home Assistant integration polls) 200 times in sequence and 200 more times across 20 concurrent tasks.

Results (2026-12-18; WSL2 Ubuntu on Windows 11, AMD Ryzen 7 7800X3D, Python 3.13, release wheel):

Median of 7 fresh-process runs each.

| Metric | veeam-br 0.7.1 | veeam-br 1.1 (Rust core) | Change |
|---|---:|---:|---:|
| Install size, package + deps (MB) | 44.8 | 12.7 | 3.5x smaller |
| Import time (ms) | 36 | 66 | 1.8x slower |
| Process start to first result (ms) | 817 | 136 | 6.0x faster |
| RSS after import (MB) | 26.8 | 34.8 | 1.3x larger |
| RSS after first call (MB) | 75.3 | 39.4 | 1.9x smaller |
| RSS after 400 calls (MB) | 77.6 | 49.9 | 1.6x smaller |
| Latency p50, 200 job states (ms) | 2.44 | 1.26 | 1.9x faster |
| Latency p95 (ms) | 3.27 | 1.59 | 2.1x faster |
| Sequential calls/s | 380 | 653 | 1.7x faster |
| Concurrent calls/s (20 tasks) | 488 | 1410 | 2.9x faster |
| CPU per call (ms) | 2.17 | 1.03 | 2.1x faster |

- *Install size* counts each SDK's whole dependency closure: httpx, attrs, dateutil and others for 0.7.1; Pydantic and its dependencies for 1.1.
- 1.1 imports Pydantic and builds its model classes at import, so its import time is higher; every call after that is cheaper.
- Both SDKs return model objects. 1.1 builds Pydantic models from the JSON the Rust core fetched.
