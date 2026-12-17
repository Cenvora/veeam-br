"""Generate every language's API surface from specs/vbr_rest_*.json.

Adding a Veeam release is: drop its spec (as downloaded from the server) into specs/, run this script, commit.

The specs are merged into ONE operation table instead of one client per version:
VBR's REST API is close to additive between revisions, so each operation (and each
query parameter) records the first and last API version that has it, and the core
refuses calls the negotiated server version cannot serve.

Outputs:
  crates/veeam-br-core/src/generated.rs   operation table used by the Rust core
  python/veeam_br/_api.pyi                typed method stubs for the Python wrapper
  go/vbr/operations.go                    operation-id constants for the Go wrapper

Standard library only, so it runs anywhere CI has a Python.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_RE = re.compile(r"vbr_rest_(\d+)\.(\d+)-rev(\d+)\.json$")
METHODS = ("get", "post", "put", "delete", "patch")
PY_KEYWORDS = {"from", "import", "class", "def", "global", "type", "filter", "id", "format"}


def version_key(name: str) -> tuple[int, int, int]:
    m = SPEC_RE.search(name)
    if not m:
        raise SystemExit(f"spec file name not recognised: {name}")
    return tuple(int(g) for g in m.groups())  # type: ignore[return-value]


def version_str(v: tuple[int, int, int]) -> str:
    return f"{v[0]}.{v[1]}-rev{v[2]}"


def snake(name: str) -> str:
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    return re.sub(r"[^0-9a-zA-Z]+", "_", s).strip("_").lower()


@dataclass
class Param:
    name: str
    location: str  # "path" | "query"
    py_type: str
    required: bool
    since: tuple[int, int, int]
    until: tuple[int, int, int]


@dataclass
class Op:
    op_id: str
    method: str
    path: str
    tag: str
    body: str  # "none" | "json" | "form" | "binary" | "multipart"
    body_required: bool
    response: str  # "json" | "binary" | "empty"
    since: tuple[int, int, int]
    until: tuple[int, int, int]
    summary: str = ""
    params: dict[str, Param] = field(default_factory=dict)

    @property
    def paginated(self) -> bool:
        return "skip" in self.params and "limit" in self.params


def py_type(schema: dict | None, spec: dict) -> str:
    if not schema:
        return "Any"
    if "$ref" in schema:
        target = spec["components"]["schemas"].get(schema["$ref"].rsplit("/", 1)[-1], {})
        if "enum" in target:
            return "str"
        return py_type(target, spec) if target.get("type") in ("string", "integer", "number", "boolean") else "Any"
    t = schema.get("type")
    if t == "array":
        return f"list[{py_type(schema.get('items'), spec)}]"
    return {"string": "str", "integer": "int", "number": "float", "boolean": "bool"}.get(t, "Any")


def body_kind(content: dict) -> str:
    if not content:
        return "none"
    if "application/json" in content:
        return "json"
    if "application/x-www-form-urlencoded" in content:
        return "form"
    if "multipart/form-data" in content:
        return "multipart"
    return "binary"


def response_kind(responses: dict) -> str:
    for code, resp in responses.items():
        if code.startswith("2"):
            content = resp.get("content") or {}
            if "application/json" in content:
                return "json"
            if content:
                return "binary"
    return "empty"


def merge(spec_files: list[Path]) -> tuple[dict[str, Op], list[tuple[int, int, int]]]:
    ops: dict[str, Op] = {}
    versions = []
    for f in spec_files:
        v = version_key(f.name)
        versions.append(v)
        spec = json.loads(f.read_text(encoding="utf-8"))
        declared = spec.get("info", {}).get("version")
        if declared and declared != version_str(v):
            raise SystemExit(f"{f.name} declares version {declared}")
        for path, item in spec["paths"].items():
            shared = item.get("parameters", [])
            for method in METHODS:
                o = item.get(method)
                if not o:
                    continue
                op_id = o["operationId"]
                body = o.get("requestBody") or {}
                cur = ops.get(op_id)
                if cur is None:
                    cur = ops[op_id] = Op(
                        op_id, method.upper(), path, (o.get("tags") or ["Other"])[0],
                        body_kind(body.get("content", {})), bool(body.get("required")),
                        response_kind(o.get("responses", {})), v, v,
                    )
                # Newest spec wins for the shape; the version range spans all of them.
                cur.method, cur.path = method.upper(), path
                cur.body, cur.body_required = body_kind(body.get("content", {})), bool(body.get("required"))
                cur.response = response_kind(o.get("responses", {}))
                cur.summary = (o.get("summary") or "").strip()
                cur.until = v
                for p in shared + o.get("parameters", []):
                    if "$ref" in p:
                        p = spec["components"]["parameters"][p["$ref"].rsplit("/", 1)[-1]]
                    if p["in"] not in ("path", "query"):
                        continue  # x-api-version is the only header; the core sends it
                    prev = cur.params.get(p["name"])
                    cur.params[p["name"]] = Param(
                        p["name"], p["in"], py_type(p.get("schema"), spec),
                        bool(p.get("required")), prev.since if prev else v, v,
                    )
    return ops, versions


# --------------------------------------------------------------------------- Rust

def rust_ver(v: tuple[int, int, int]) -> str:
    return f"ApiVersion::new({v[0]}, {v[1]}, {v[2]})"


def rust_str(s: str) -> str:
    return json.dumps(s)


def gen_rust(ops: dict[str, Op], versions: list) -> str:
    out = [
        "// @generated by codegen/gen.py from specs/. Do not edit.",
        "use crate::operation::{BodyKind, Operation, Param, ParamLocation, ResponseKind};",
        "use crate::version::ApiVersion;",
        "",
        "/// Every API version this build was generated from, oldest first.",
        f"pub const KNOWN_VERSIONS: &[ApiVersion] = &[{', '.join(rust_ver(v) for v in versions)}];",
        "",
        "/// All operations, sorted by operation id (binary-searchable).",
        "pub static OPERATIONS: &[Operation] = &[",
    ]
    for op in sorted(ops.values(), key=lambda o: o.op_id):
        params = ", ".join(
            "Param { name: %s, snake: %s, location: ParamLocation::%s, required: %s, since: %s, until: %s }"
            % (rust_str(p.name), rust_str(snake(p.name)), p.location.capitalize(),
               str(p.required).lower(), rust_ver(p.since), rust_ver(p.until))
            for p in op.params.values()
        )
        out.append(
            "    Operation { id: %s, snake: %s, method: %s, path: %s, tag: %s, body: BodyKind::%s, "
            "body_required: %s, response: ResponseKind::%s, since: %s, until: %s, params: &[%s] },"
            % (rust_str(op.op_id), rust_str(snake(op.op_id)), rust_str(op.method), rust_str(op.path),
               rust_str(op.tag), op.body.capitalize(), str(op.body_required).lower(),
               op.response.capitalize(), rust_ver(op.since), rust_ver(op.until), params)
        )
    out += ["];", ""]
    return "\n".join(out)


# --------------------------------------------------------------------------- Python

def py_arg(name: str) -> str:
    s = snake(name)
    return s + "_" if s in PY_KEYWORDS or s == "body" else s


def gen_pyi(ops: dict[str, Op], versions: list) -> str:
    out = [
        "# @generated by codegen/gen.py from specs/. Do not edit.",
        "from typing import Any",
        "",
        f"KNOWN_VERSIONS: list[str]  # {', '.join(version_str(v) for v in versions)}",
        "",
        "class Api:",
    ]
    for op in sorted(ops.values(), key=lambda o: snake(o.op_id)):
        req = [p for p in op.params.values() if p.required]
        opt = [p for p in op.params.values() if not p.required]
        args = ["self"] + [f"{py_arg(p.name)}: {p.py_type}" for p in req]
        if op.body in ("json", "form") and op.body_required:
            args.append("body: Any")
        args.append("*")
        args += [f"{py_arg(p.name)}: {p.py_type} | None = None" for p in opt]
        if op.body in ("json", "form") and not op.body_required:
            args.append("body: Any = None")
        if args[-1] == "*":
            args.pop()
        avail = f"API {version_str(op.since)}+" + ("" if op.until == versions[-1] else f", removed after {version_str(op.until)}")
        doc = f"{op.method} {op.path} ({avail})"
        if op.summary:
            doc = f"{op.summary}\n\n        {doc}"
        out.append(f"    async def {snake(op.op_id)}({', '.join(args)}) -> Any:")
        out.append(f'        """{doc}"""')
        if op.paginated:
            out.append(f"    async def {snake(op.op_id)}_all({', '.join(a for a in args if not a.startswith(('skip', 'limit')))}) -> list[Any]:")
            out.append('        """Every page of %s, concatenated."""' % snake(op.op_id))
    out.append("")
    return "\n".join(out)


# --------------------------------------------------------------------------- Go

def go_name(op_id: str) -> str:
    return "Op" + op_id[0].upper() + op_id[1:]


def gen_go(ops: dict[str, Op], versions: list) -> str:
    out = [
        "// Code generated by codegen/gen.py from specs/. DO NOT EDIT.",
        "",
        "package vbr",
        "",
        "// KnownVersions lists the API versions this build was generated from, oldest first.",
        "var KnownVersions = []string{%s}" % ", ".join(json.dumps(version_str(v)) for v in versions),
        "",
        "// Operation ids accepted by Client.Call.",
        "const (",
    ]
    rows = [
        (go_name(op.op_id), json.dumps(op.op_id), f"{op.method} {op.path} (API {version_str(op.since)}+)")
        for op in sorted(ops.values(), key=lambda o: o.op_id)
    ]
    # Pad the columns the way gofmt aligns them, so the file needs no formatting pass.
    name_w = max(len(n) for n, _, _ in rows)
    value_w = max(len(v) for _, v, _ in rows)
    for name, value, comment in rows:
        out.append(f"\t{name:<{name_w}} = {value:<{value_w}} // {comment}")
    out += [")", ""]
    return "\n".join(out)


def main() -> int:
    specs = sorted((ROOT / "specs").glob("vbr_rest_*.json"), key=lambda f: version_key(f.name))
    if not specs:
        raise SystemExit("no specs found in specs/")
    ops, versions = merge(specs)
    targets = {
        ROOT / "crates/veeam-br-core/src/generated.rs": gen_rust(ops, versions),
        ROOT / "python/veeam_br/_api.pyi": gen_pyi(ops, versions),
        ROOT / "go/vbr/operations.go": gen_go(ops, versions),
    }
    for path, text in targets.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    removed = sum(1 for o in ops.values() if o.until != versions[-1])
    print(f"{len(specs)} specs ({version_str(versions[0])}..{version_str(versions[-1])}): "
          f"{len(ops)} operations, {removed} removed in later versions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
