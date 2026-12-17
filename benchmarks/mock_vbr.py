"""Minimal VBR REST mock for SDK benchmarks: token, job states (paged), swagger probe.

Usage: python mock_vbr.py PORT [JOBS]
"""

import json
import sys
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(sys.argv[1])
JOBS = int(sys.argv[2]) if len(sys.argv) > 2 else 200

STATES = [
    {
        "id": str(uuid.UUID(int=i + 1)),
        "name": f"Backup Job {i:03d}",
        "type": "VSphereBackup",
        "description": "Nightly backup of production VMs",
        "status": "Inactive",
        "lastResult": "Success",
        "workload": "Vm",
        "objectsCount": 12,
        "highPriority": False,
        "progressPercent": 0,
        "lastRun": "2026-12-16T22:00:00.000+00:00",
        "nextRun": "2026-12-17T22:00:00.000+00:00",
        "repositoryId": str(uuid.UUID(int=999)),
        "repositoryName": "Default Backup Repository",
        "sessionId": str(uuid.UUID(int=10_000 + i)),
    }
    for i in range(JOBS)
]

TOKEN = json.dumps(
    {
        "access_token": "bench-access",
        "token_type": "bearer",
        "refresh_token": "bench-refresh",
        "expires_in": 900,
        ".issued": "2026-12-17T00:00:00.000+00:00",
        ".expires": "2099-12-17T00:00:00.000+00:00",
    }
).encode()


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format, *args):  # noqa: A002  # quiet
        pass

    def _send(self, code, body=b"", ctype="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _drain(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n:
            self.rfile.read(n)

    def do_POST(self):
        self._drain()
        path = urlparse(self.path).path
        if path == "/api/oauth2/token":
            return self._send(200, TOKEN)
        if path == "/api/oauth2/logout":
            return self._send(200)
        self._send(404, b'{"errorCode":"NotFound","message":"no route"}')

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        u = urlparse(self.path)
        if u.path.startswith("/swagger/"):
            return self._send(200, b"{}")
        if u.path == "/api/v1/jobs/states":
            q = parse_qs(u.query)
            skip = int(q.get("skip", ["0"])[0])
            limit = int(q.get("limit", ["200"])[0])
            page = STATES[skip : skip + limit]
            body = json.dumps(
                {"data": page, "pagination": {"total": len(STATES), "count": len(page), "skip": skip, "limit": limit}}
            ).encode()
            return self._send(200, body)
        self._send(404, b'{"errorCode":"NotFound","message":"no route"}')


ThreadingHTTPServer.daemon_threads = True
ThreadingHTTPServer.request_queue_size = 256
ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
