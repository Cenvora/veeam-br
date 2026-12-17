"""Generate every language's API surface from specs/vbr_rest_*.json.

Adding a Veeam release is: drop its spec (as downloaded from the server) into specs/, run this script, commit.

The specs are merged into ONE operation table instead of one client per version:
VBR's REST API is close to additive between revisions, so each operation (and each
query parameter) records the first and last API version that has it, and the core
refuses calls the negotiated server version cannot serve.

Outputs:
  crates/veeam-br-core/src/generated.rs   operation table used by the Rust core
  python/veeam_br/_api.pyi                typed method stubs for the Python wrapper
  python/veeam_br/models.pyi              TypedDicts for every schema (request and response bodies)
  python/veeam_br/models.py               runtime half of models: each name maps to dict/str/...
  go/vbr/operations.go                    operation-id constants for the Go wrapper

Standard library only, so it runs anywhere CI has a Python.
"""

from __future__ import annotations

import json
import keyword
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
    major, minor, rev = (int(g) for g in m.groups())
    return major, minor, rev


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
    body_schema: dict | None = None  # JSON request body schema (newest spec)
    resp_schema: dict | None = None  # JSON 2xx response schema (newest spec)

    @property
    def paginated(self) -> bool:
        return "skip" in self.params and "limit" in self.params


def py_type(schema: dict | None, spec: dict) -> str:
    if not schema:
        return "Any"
    if "$ref" in schema:
        target = spec["components"]["schemas"].get(schema["$ref"].rsplit("/", 1)[-1], {})
        if "enum" in target:
            return "m." + schema["$ref"].rsplit("/", 1)[-1]  # Literal alias in models.pyi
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


def json_schema(content: dict | None) -> dict | None:
    return ((content or {}).get("application/json") or {}).get("schema")


def response_schema(responses: dict) -> dict | None:
    for code, resp in responses.items():
        if code.startswith("2"):
            return json_schema(resp.get("content"))
    return None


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
                        op_id,
                        method.upper(),
                        path,
                        (o.get("tags") or ["Other"])[0],
                        body_kind(body.get("content", {})),
                        bool(body.get("required")),
                        response_kind(o.get("responses", {})),
                        v,
                        v,
                    )
                # Newest spec wins for the shape; the version range spans all of them.
                cur.method, cur.path = method.upper(), path
                cur.body, cur.body_required = body_kind(body.get("content", {})), bool(body.get("required"))
                cur.response = response_kind(o.get("responses", {}))
                cur.summary = (o.get("summary") or "").strip()
                cur.body_schema = json_schema(body.get("content")) if cur.body == "json" else None
                cur.resp_schema = response_schema(o.get("responses", {}))
                cur.until = v
                for p in shared + o.get("parameters", []):
                    if "$ref" in p:
                        p = spec["components"]["parameters"][p["$ref"].rsplit("/", 1)[-1]]
                    if p["in"] not in ("path", "query"):
                        continue  # x-api-version is the only header; the core sends it
                    prev = cur.params.get(p["name"])
                    cur.params[p["name"]] = Param(
                        p["name"],
                        p["in"],
                        py_type(p.get("schema"), spec),
                        bool(p.get("required")),
                        prev.since if prev else v,
                        v,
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
            % (
                rust_str(p.name),
                rust_str(snake(p.name)),
                p.location.capitalize(),
                str(p.required).lower(),
                rust_ver(p.since),
                rust_ver(p.until),
            )
            for p in op.params.values()
        )
        out.append(
            "    Operation { id: %s, snake: %s, method: %s, path: %s, tag: %s, body: BodyKind::%s, "
            "body_required: %s, response: ResponseKind::%s, since: %s, until: %s, params: &[%s] },"
            % (
                rust_str(op.op_id),
                rust_str(snake(op.op_id)),
                rust_str(op.method),
                rust_str(op.path),
                rust_str(op.tag),
                op.body.capitalize(),
                str(op.body_required).lower(),
                op.response.capitalize(),
                rust_ver(op.since),
                rust_ver(op.until),
                params,
            )
        )
    out += ["];", ""]
    return "\n".join(out)


# --------------------------------------------------------------------------- Python models
#
# Responses stay plain dicts at runtime (nothing is parsed, so an unexpected null from
# the server cannot break a call). The shapes are described for type checkers and IDEs
# as TypedDicts in models.pyi; models.py hands back dict/str for every name at runtime.


def merge_schemas(spec_files: list[Path]) -> dict[str, dict]:
    """Every component schema of every spec. The newest definition wins, but properties
    and enum values from older revisions are kept so responses from older servers fit."""
    merged: dict[str, dict] = {}
    for f in spec_files:
        for name, schema in json.loads(f.read_text(encoding="utf-8"))["components"]["schemas"].items():
            old = merged.get(name)
            new = json.loads(json.dumps(schema))
            if old is not None:
                if "enum" in new and "enum" in old:
                    new["enum"] = old["enum"] + [v for v in new["enum"] if v not in old["enum"]]
                if "properties" in old and "properties" in new:
                    for key, prop in old["properties"].items():
                        new["properties"].setdefault(key, prop)
            merged[name] = new
    return merged


def ref_name(schema: dict) -> str:
    return schema["$ref"].rsplit("/", 1)[-1]


def first_sentence(text: str | None) -> str:
    text = " ".join((text or "").split())
    m = re.match(r"(.+?\.)(\s|$)", text)
    return (m.group(1) if m else text).replace("\\", "\\\\").replace('"""', "'''")


class ModelEmitter:
    def __init__(self, schemas: dict[str, dict]) -> None:
        self.schemas = schemas

    def kind(self, name: str) -> str:
        """'typeddict', 'enum' or 'alias' for a component schema."""
        s = self.schemas.get(name, {})
        if "enum" in s:
            return "enum"
        if "allOf" in s or s.get("properties"):
            return "typeddict"
        return "alias"

    def ts(self, schema: dict | None, prefix: str = "") -> str:
        """Type expression for a schema; prefix qualifies model names (e.g. 'm.')."""
        if not schema:
            return "_t.Any"
        if "$ref" in schema:
            name = ref_name(schema)
            t = prefix + name if name in self.schemas else "_t.Any"
        elif schema.get("allOf") and len(schema["allOf"]) == 1:
            t = self.ts(schema["allOf"][0], prefix)
        elif schema.get("oneOf") or schema.get("anyOf"):
            t = " | ".join(dict.fromkeys(self.ts(s, prefix) for s in schema.get("oneOf") or schema["anyOf"]))
        elif "enum" in schema:
            t = f"_t.Literal[{', '.join(json.dumps(v) for v in schema['enum'])}]"
        else:
            typ = schema.get("type")
            if typ == "array":
                t = f"list[{self.ts(schema.get('items'), prefix)}]"
            elif typ == "object" or "properties" in schema:
                extra = schema.get("additionalProperties")
                t = f"dict[str, {self.ts(extra, prefix) if isinstance(extra, dict) else '_t.Any'}]"
            else:
                t = {"string": "str", "integer": "int", "number": "float", "boolean": "bool"}.get(typ, "_t.Any")
        return f"{t} | None" if schema.get("nullable") and t != "_t.Any" else t

    def parts(self, name: str) -> tuple[list[str], dict[str, dict], set[str]]:
        """Base TypedDicts, own properties and own required keys of a schema."""
        s = self.schemas[name]
        bases, props, required = [], dict(s.get("properties") or {}), set(s.get("required") or [])
        for part in s.get("allOf") or []:
            if "$ref" in part:
                if self.kind(ref_name(part)) == "typeddict":
                    bases.append(ref_name(part))
            else:
                props.update(part.get("properties") or {})
                required |= set(part.get("required") or [])
        return bases, props, required

    def all_fields(self, name: str, seen: frozenset = frozenset()) -> dict[str, tuple[dict, bool]]:
        """Every field of a schema, inherited ones included: key -> (schema, required)."""
        if name in seen:
            return {}
        bases, props, required = self.parts(name)
        out: dict[str, tuple[dict, bool]] = {}
        for base in bases:
            out.update(self.all_fields(base, seen | {name}))
        for key, prop in props.items():
            if key not in out:
                out[key] = (prop, key in required)
        return out

    def field(self, key: str, prop: dict, required: bool) -> str:
        t = self.ts(prop)
        return f"_te.Required[{t}]" if required else f"_te.NotRequired[{t}]"

    def emit(self, name: str) -> list[str]:
        s = self.schemas[name]
        kind = self.kind(name)
        doc = first_sentence(s.get("description"))
        if kind == "enum":
            return [f"{name}: _te.TypeAlias = {self.ts({'enum': s['enum']})}"]
        if kind == "alias":
            return [f"{name}: _te.TypeAlias = {self.ts({k: v for k, v in s.items() if k != 'nullable'})}"]
        bases, props, required = self.parts(name)
        inherited = {k for b in bases for k in self.all_fields(b)}
        own = {k: v for k, v in props.items() if k not in inherited}  # TypedDicts cannot re-declare keys
        clash = len(inherited) < sum(len(self.all_fields(b)) for b in bases)
        if clash or any(not k.isidentifier() or keyword.iskeyword(k) for k in self.all_fields(name)):
            # Keys that are not identifiers (".expires", "from") or overlapping bases: functional form.
            fields = ", ".join(f"{json.dumps(k)}: {self.field(k, p, r)}" for k, (p, r) in self.all_fields(name).items())
            return [f'{name} = _t.TypedDict("{name}", {{{fields}}})']
        out = [f"class {name}({', '.join(bases) or '_t.TypedDict'}):"]
        if doc:
            out.append(f'    """{doc}"""')
        for key, prop in own.items():
            out.append(f"    {key}: {self.field(key, prop, key in required)}")
            if d := first_sentence(prop.get("description")):
                out.append(f'    """{d}"""')
        if len(out) == 1:
            out.append("    ...")
        return out


def gen_models_pyi(em: ModelEmitter, versions: list) -> str:
    out = [
        "# @generated by codegen/gen.py from specs/. Do not edit.",
        '"""Request and response shapes of the VBR REST API as TypedDicts.',
        "",
        "Calls return plain dicts with the API's camelCase keys; these types describe them for",
        "type checkers and IDEs. Dates, UUIDs and enum values arrive as strings. Fields from",
        f"every API revision ({version_str(versions[0])} to {version_str(versions[-1])}) are included,",
        "so a field may be absent on an older server.",
        '"""',
        "",
        "import typing as _t",
        "",
        "import typing_extensions as _te",
        "",
    ]
    for name in sorted(em.schemas):
        out += em.emit(name)
    out.append("")
    return "\n".join(out)


def gen_models_py(em: ModelEmitter) -> str:
    """Runtime side of models.pyi: every name is the builtin its TypedDict/alias stands for."""
    builtin = {"typeddict": "dict", "enum": "str"}
    groups: dict[str, list[str]] = {}
    for name in sorted(em.schemas):
        kind = em.kind(name)
        if kind == "alias":
            t = em.ts({k: v for k, v in em.schemas[name].items() if k != "nullable"})
            kind_t = (
                t.split("[", 1)[0]
                if t.split("[", 1)[0] in ("str", "int", "float", "bool", "list", "dict")
                else "object"
            )
        else:
            kind_t = builtin[kind]
        groups.setdefault(kind_t, []).append(name)
    out = [
        "# @generated by codegen/gen.py from specs/. Do not edit.",
        '"""Request and response shapes of the VBR REST API (see models.pyi for the types).',
        "",
        "At runtime a TypedDict is a plain dict, so ``JobStartSpec(isFullBackup=True)`` builds a",
        "dict and every name resolves to the builtin it describes, without defining any classes.",
        '"""',
        "",
        "from typing import Any",
        "",
        "_TYPES: dict[str, type] = {}",
    ]
    for t, names in sorted(groups.items()):
        out.append(f"_TYPES.update(dict.fromkeys({json.dumps(names)}, {t}))")
    out += [
        "",
        "",
        "def __getattr__(name: str) -> Any:",
        "    try:",
        "        return _TYPES[name]",
        "    except KeyError:",
        '        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from None',
        "",
        "",
        "def __dir__() -> list[str]:",
        "    return sorted(_TYPES)",
        "",
    ]
    return "\n".join(out)


# --------------------------------------------------------------------------- Python


def py_arg(name: str) -> str:
    s = snake(name)
    return s + "_" if s in PY_KEYWORDS or s == "body" else s


def returns(op: Op, em: ModelEmitter) -> tuple[str, str]:
    """(return type, item type for *_all) of an operation."""
    if op.response == "empty":
        return "None", "_t.Any"
    if op.response != "json":
        return "_t.Any", "_t.Any"
    ret = em.ts(op.resp_schema, "m.")
    item = "_t.Any"
    if op.resp_schema and "$ref" in op.resp_schema:
        data = (em.schemas.get(ref_name(op.resp_schema), {}).get("properties") or {}).get("data") or {}
        if data.get("type") == "array":
            item = em.ts(data.get("items"), "m.")
    return ret, item


# Operations VeeamClient implements itself; the stub must not redeclare them.
CLIENT_METHODS = {"logout"}


def gen_pyi(ops: dict[str, Op], versions: list, em: ModelEmitter) -> str:
    out = [
        "# @generated by codegen/gen.py from specs/. Do not edit.",
        "import typing as _t",
        "from typing import Any",
        "",
        "from . import models as m",
        "",
        f"KNOWN_VERSIONS: list[str]  # {', '.join(version_str(v) for v in versions)}",
        "",
        "class Api:",
    ]
    for op in sorted(ops.values(), key=lambda o: snake(o.op_id)):
        if snake(op.op_id) in CLIENT_METHODS:
            continue  # VeeamClient defines these itself
        req = [p for p in op.params.values() if p.required]
        opt = [p for p in op.params.values() if not p.required]
        body_t = em.ts(op.body_schema, "m.") if op.body == "json" else "Any"
        ret, item = returns(op, em)
        args = ["self"] + [f"{py_arg(p.name)}: {p.py_type}" for p in req]
        if op.body in ("json", "form") and op.body_required:
            args.append(f"body: {body_t}")
        args.append("*")
        args += [f"{py_arg(p.name)}: {p.py_type} | None = None" for p in opt]
        if op.body in ("json", "form") and not op.body_required:
            args.append(f"body: {body_t} | None = None")
        if args[-1] == "*":
            args.pop()
        avail = f"API {version_str(op.since)}+" + (
            "" if op.until == versions[-1] else f", removed after {version_str(op.until)}"
        )
        doc = f"{op.method} {op.path} ({avail})"
        if op.summary:
            doc = f"{op.summary}\n\n        {doc}"
        out.append(f"    async def {snake(op.op_id)}({', '.join(args)}) -> {ret}:")
        out.append(f'        """{doc}"""')
        if op.paginated:
            all_args = [a for a in args if not a.startswith(("skip:", "limit:"))]
            if all_args[-1] == "*":
                all_args.pop()
            out.append(f"    async def {snake(op.op_id)}_all({', '.join(all_args)}) -> list[{item}]:")
            out.append(f'        """Every page of {snake(op.op_id)}, concatenated."""')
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
    em = ModelEmitter(merge_schemas(specs))
    targets = {
        ROOT / "crates/veeam-br-core/src/generated.rs": gen_rust(ops, versions),
        ROOT / "python/veeam_br/_api.pyi": gen_pyi(ops, versions, em),
        ROOT / "python/veeam_br/models.pyi": gen_models_pyi(em, versions),
        ROOT / "python/veeam_br/models.py": gen_models_py(em),
        ROOT / "go/vbr/operations.go": gen_go(ops, versions),
    }
    for path, text in targets.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    removed = sum(1 for o in ops.values() if o.until != versions[-1])
    print(
        f"{len(specs)} specs ({version_str(versions[0])}..{version_str(versions[-1])}): "
        f"{len(ops)} operations, {removed} removed in later versions"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
