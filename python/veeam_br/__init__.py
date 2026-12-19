"""Async client for the Veeam Backup & Replication REST API.

The client keeps the 0.x interface::

    async with VeeamClient("https://vbr:9419", user, password) as vbr:
        await vbr.connect()
        jobs = await vbr.get_all_jobs_all(type_filter=EJobType.BACKUP)
        job = await vbr.get_job(jobs[0].id)

    # 0.x style still works:
    fn = vbr.api("jobs").get_all_jobs
    result = await vbr.call(fn, limit=50)

Responses are Pydantic models from ``veeam_br.models`` with the 0.x class, field and enum
names. Fields the spec does not list land in ``model.additional_properties``. Errors are
raised as the exceptions in ``veeam_br.errors`` instead of being returned as ``Error``.
"""

from __future__ import annotations

import asyncio
import datetime
import enum
import json
import ssl
import typing
import uuid
import warnings
from typing import TYPE_CHECKING, Any

from pydantic import BaseModel, TypeAdapter, ValidationError

from . import _compat, _core, _model_specs, models
from .discovery import DEFAULT_PORTS, RestApiEndpoint, detect_api_version, detect_rest_api
from .errors import (
    ApiError,
    ArgumentError,
    AuthError,
    NotInVersionError,
    SessionError,
    TransportError,
    UnsupportedError,
    VeeamError,
)

__all__ = [
    "DEFAULT_PORTS",
    "KNOWN_VERSIONS",
    "ApiError",
    "ArgumentError",
    "AuthError",
    "NotInVersionError",
    "RestApiEndpoint",
    "SessionError",
    "TransportError",
    "UnsupportedError",
    "VeeamClient",
    "VeeamError",
    "detect_api_version",
    "detect_rest_api",
    "models",
    "supports",
]
__version__: str = _core.__version__

KNOWN_VERSIONS: list[str] = _core.known_versions()
_OPS: dict[str, dict[str, Any]] = {op["snake"]: op for op in _core.operations()}
DEFAULT_TIMEOUT = 30.0

_compat.install(KNOWN_VERSIONS)


def supports(api_version: str, operation: str, parameter: str | None = None) -> bool:
    """Whether ``api_version`` has ``operation`` and, if given, its ``parameter``.

    Names are snake_case or the operationId; ``parameter`` is a parameter's
    snake_case name or ``"body"`` for the request body. A version newer than any
    this build knows keeps what the newest one had. Useful to check a feature
    before calling it: ``supports("1.3-rev1", "apply_backup_layout", "disk_management_session_id")`` is False.
    """
    return _core.supports(api_version, operation, parameter and parameter.removesuffix("_"))


if TYPE_CHECKING:
    from typing_extensions import Self

    from ._api import Api as _Base
else:
    _Base = object


# --------------------------------------------------------------------------- responses


class _TypeNames(dict):
    """Names a response type string uses; model and enum names resolve from ``models``."""

    def __missing__(self, key: str) -> Any:
        return getattr(models, key)


_NAMES = _TypeNames(list=list, dict=dict, str=str, int=int, float=float, bool=bool, _t=typing)
_NAMES.update(_DT=datetime.datetime, _UUID=uuid.UUID)
_ADAPTERS: dict[str, TypeAdapter[Any]] = {}
_MAX_REPAIRS = 5


def _adapter(type_name: str) -> TypeAdapter[Any]:
    adapter = _ADAPTERS.get(type_name)
    if adapter is None:
        # The strings come from _model_specs, which the generator writes; no user input.
        adapter = TypeAdapter(eval(type_name, {"__builtins__": {}}, _NAMES))
        _ADAPTERS[type_name] = adapter
    return adapter


def _child(parent: Any, part: str | int) -> Any:
    if isinstance(parent, dict):
        return parent.get(part)
    if isinstance(parent, list) and isinstance(part, int) and part < len(parent):
        return parent[part]
    return None


def _drop_invalid(data: Any, error: ValidationError) -> bool:
    """Null each value the error points at (or drop it from its list). False if none could be."""
    deletions: dict[tuple[int, int], tuple[list[Any], int]] = {}
    for err in error.errors():
        loc = err["loc"]
        if not loc:
            return False
        parent = data
        for part in loc[:-1]:
            parent = _child(parent, part)
        key = loc[-1]
        if isinstance(parent, dict) and key in parent and parent[key] is not None:
            parent[key] = None
        elif isinstance(parent, list) and isinstance(key, int) and key < len(parent):
            deletions[(id(parent), key)] = (parent, key)
        else:
            return False
    for items, index in sorted(deletions.values(), key=lambda d: d[1], reverse=True):
        del items[index]
    return True


def _parse(operation: str, type_name: str, raw: bytes) -> Any:
    """Validate a response; values that break the spec are dropped with a warning, not raised."""
    adapter = _adapter(type_name)
    try:
        return adapter.validate_json(raw)
    except ValidationError as err:
        error = err
    try:
        data = json.loads(raw)
    except ValueError:
        raise error from None  # not JSON at all: nothing to repair
    dropped: list[str] = []
    for _ in range(_MAX_REPAIRS):
        dropped += [".".join(map(str, e["loc"])) for e in error.errors()]
        if not _drop_invalid(data, error):
            raise error
        try:
            value = adapter.validate_python(data)
        except ValidationError as err:
            error = err
            continue
        warnings.warn(
            f"{operation}: dropped values that do not match the API spec: {', '.join(dropped)}",
            stacklevel=4,
        )
        return value
    raise error


# --------------------------------------------------------------------------- requests


def _wire_value(value: Any) -> Any:
    """A request value as JSON: models, enums, UUIDs and datetimes become their JSON form."""
    if isinstance(value, BaseModel):
        return value.model_dump(mode="json", by_alias=True, exclude_unset=True)
    if isinstance(value, enum.Enum):
        return value.value
    if isinstance(value, uuid.UUID):
        return str(value)
    if isinstance(value, (datetime.datetime, datetime.date)):
        return value.isoformat()
    if isinstance(value, (list, tuple)):
        return [_wire_value(v) for v in value]
    if isinstance(value, dict):
        return {k: _wire_value(v) for k, v in value.items()}
    to_dict = getattr(value, "to_dict", None)  # a 0.x attrs model
    if callable(to_dict):
        return _wire_value(to_dict())
    return value


def _wire_kwargs(op: dict[str, Any], args: tuple, kwargs: dict[str, Any]) -> tuple[dict, Any]:
    """Map Python arguments onto the core's params dict and request body."""
    positional = op["positional"]
    if len(args) > len(positional):
        raise ArgumentError(f"{op['snake']}() takes {len(positional)} positional arguments")
    named = dict(zip(positional, args, strict=False))
    for key, value in kwargs.items():
        if key in ("client", "x_api_version"):  # passed by 0.x-style callers; the client owns both
            continue
        if key in named:
            raise ArgumentError(f"{op['snake']}() got multiple values for {key!r}")
        named[key] = value
    body = named.pop("body", None)
    # Parameters that clash with Python keywords (id, type, from...) carry a trailing
    # underscore in the stub; the wire name has none.
    params = {k.removesuffix("_"): _wire_value(v) for k, v in named.items() if v is not None}
    return params, _wire_value(body)


def _tls_options(verify_ssl: bool | ssl.SSLContext | str, ca_pem: str | None) -> tuple[bool, str | None]:
    """0.x's verify_ssl (bool, CA file path or SSLContext) as the core's verify_tls and ca_pem."""
    if isinstance(verify_ssl, str):
        with open(verify_ssl, encoding="utf-8") as f:
            return True, f.read()
    if isinstance(verify_ssl, ssl.SSLContext):
        if verify_ssl.verify_mode == ssl.CERT_NONE:
            return False, ca_pem
        certs = verify_ssl.get_ca_certs(binary_form=True)
        pem = "".join(ssl.DER_cert_to_PEM_cert(c) for c in certs)
        return True, ca_pem or pem or None
    return bool(verify_ssl), ca_pem


def _timeout_seconds(timeout: Any) -> float:
    if timeout is None:  # 0.x: wait indefinitely
        return 86400.0
    read = getattr(timeout, "read", timeout)  # an httpx Timeout
    return float(read) if read is not None else 86400.0


# --------------------------------------------------------------------------- client


class ApiNamespace:
    """``vc.api("jobs").get_all_jobs``: operations as 0.x-style functions for ``vc.call``."""

    def __init__(self, client: VeeamClient, tag: str) -> None:
        self._client = client
        self._tag = tag

    def __getattr__(self, name: str) -> Any:
        return self._client._function(name)

    def __repr__(self) -> str:
        return f"<ApiNamespace {self._tag}>"


class VeeamClient(_Base):
    """One VBR session, with the 0.x constructor: ``VeeamClient(host, username, password)``.

    ``api_version`` defaults to the newest version both sides speak. ``verify_ssl`` is a
    bool, a CA bundle path or an ``ssl.SSLContext``; ``ca_pem`` adds a CA as PEM text.
    Redirects are refused unless ``follow_redirects=True``; ``max_response_bytes`` caps each
    response body (``0`` lifts the limit).
    Log in with ``await vc.connect()``; any call also logs in if that has not happened yet.
    """

    def __init__(
        self,
        host: str,
        username: str,
        password: str,
        api_version: str | None = None,
        verify_ssl: bool | ssl.SSLContext | str = True,
        timeout: Any = DEFAULT_TIMEOUT,
        *,
        ca_pem: str | None = None,
        follow_redirects: bool = False,
        max_response_bytes: int = 16 * 1024 * 1024,
    ) -> None:
        if api_version is not None and api_version not in KNOWN_VERSIONS:
            raise ValueError(f"Unsupported API version: {api_version}")
        self.host = host
        self.username = username
        self._password = password
        self._requested_version = api_version
        self.verify_ssl = verify_ssl
        self.timeout = timeout
        self._verify_tls, self._ca_pem = _tls_options(verify_ssl, ca_pem)
        self._core: _core.Client | None = None
        self.follow_redirects = follow_redirects
        self.max_response_bytes = max_response_bytes
        self._connect_lock = asyncio.Lock()

    # ---- session

    async def connect(self) -> None:
        """Log in with the password grant. Raises ``AuthError`` if the server refuses."""
        async with self._connect_lock:
            if self._core is not None:
                return
            self._core = await _core.Client.connect(
                self.host,
                self.username,
                self._password,
                api_version=self._requested_version,
                verify_tls=self._verify_tls,
                ca_pem=self._ca_pem,
                timeout=_timeout_seconds(self.timeout),
                follow_redirects=self.follow_redirects,
                max_response_bytes=self.max_response_bytes,
            )

    async def _session(self) -> _core.Client:
        if self._core is None:
            await self.connect()
        core = self._core
        if core is None:  # logged out while connecting
            raise SessionError("the client was logged out")
        return core

    @property
    def api_version(self) -> str | None:
        """The negotiated version once connected, else the one asked for (None: newest)."""
        return self._core.api_version if self._core is not None else self._requested_version

    async def logout(self) -> None:
        core, self._core = self._core, None
        if core is not None:
            await core.logout()

    async def close(self) -> None:
        """Log out (0.x name)."""
        await self.logout()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.logout()

    # ---- calls

    async def _invoke(self, op: dict[str, Any], params: dict[str, Any], body: Any, every_page: bool) -> Any:
        core = await self._session()
        response = _model_specs.RESPONSES.get(op["snake"])
        if every_page:
            if response is None:
                return await core.call_all(op["id"], params)
            raw = await core.call_all_json(op["id"], params)
            return _parse(op["snake"], f"list[{response[1]}]", raw)
        if response is None:  # no body, or not JSON
            return await core.call(op["id"], params, body)
        return _parse(op["snake"], response[0], await core.call_json(op["id"], params, body))

    def _method(self, op: dict[str, Any], every_page: bool) -> Any:
        async def method(*args: Any, **kwargs: Any) -> Any:
            params, body = _wire_kwargs(op, args, kwargs)
            return await self._invoke(op, params, body, every_page)

        name = op["snake"] + ("_all" if every_page else "")
        method.__name__ = name
        method.__qualname__ = f"VeeamClient.{name}"
        return method

    def _function(self, name: str) -> Any:
        op = _OPS.get(name)
        if op is None:
            raise AttributeError(f"no operation {name!r}")
        return self._method(op, every_page=False)

    def api(self, name: str) -> Any:
        """0.x accessor: ``vc.api("jobs")`` is a namespace, ``vc.api("jobs.get_all_jobs")`` a function."""
        if "." in name:
            return self._function(name.rsplit(".", 1)[1])
        return ApiNamespace(self, name)

    async def call(self, fn: Any, *args: Any, **kwargs: Any) -> Any:
        """Call an operation: a function from ``api()`` or a snake_case name.

        The 0.x ``client`` and ``x_api_version`` keywords are accepted and ignored.
        """
        kwargs.pop("client", None)
        fn = getattr(fn, "_veeam_op", fn)  # an op module's asyncio, from the 0.x import paths
        if callable(fn):
            return await fn(*args, **kwargs)
        op = _OPS.get(fn)
        if op is None:
            raise ArgumentError(f"unknown operation {fn!r}")
        params, body = _wire_kwargs(op, args, kwargs)
        return await self._invoke(op, params, body, every_page=False)

    async def call_raw(self, operation: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """The response as plain dicts and lists, exactly as the server sent it."""
        return await (await self._session()).call(operation, params, _wire_value(body))

    async def call_all_raw(self, operation: str, params: dict[str, Any] | None = None) -> list[Any]:
        """Every item of every page of a paginated operation, as plain dicts."""
        return await (await self._session()).call_all(operation, params)

    def __getattr__(self, name: str) -> Any:
        if name.startswith("_"):
            raise AttributeError(name)
        if (op := _OPS.get(name)) is not None:
            return self._method(op, every_page=False)
        if name.endswith("_all") and (op := _OPS.get(name[:-4])) is not None and op["paginated"]:
            return self._method(op, every_page=True)
        raise AttributeError(f"{type(self).__name__!r} has no operation {name!r}")

    def __dir__(self) -> list[str]:
        names = set(super().__dir__()) | set(_OPS)
        names |= {f"{n}_all" for n, op in _OPS.items() if op["paginated"]}
        return sorted(names)

    def __repr__(self) -> str:
        return f"<VeeamClient host={self.host!r} api_version={self.api_version}>"
