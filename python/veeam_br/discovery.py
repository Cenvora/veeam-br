"""Find a VBR server's REST API before logging in.

Both functions are best effort: they return ``None`` when nothing answers,
and raise only for bad arguments (``ArgumentError``). The names and
arguments match 0.x's ``veeam_br.discovery``.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import Any, NamedTuple

from . import _core

DEFAULT_TIMEOUT = 8.0
"""Seconds per probe. Probes run at once, so this bounds the whole detection."""

SWAGGER_PATH = "/swagger/v{version}/swagger.json"
"""Where a server documents one API version; the ``v`` is not in ``x-api-version``."""

REST_PORT = 443
LEGACY_REST_PORT = 9419
DEFAULT_PORTS: tuple[int, ...] = (REST_PORT, LEGACY_REST_PORT)
"""VBR 12.3+ serves REST on 443; 9419 is the legacy port."""


class RestApiEndpoint(NamedTuple):
    """Where the REST API answered: the port and the newest version it serves."""

    port: int
    api_version: str

    @property
    def base_url_suffix(self) -> str:
        """``":{port}"``, to append to ``https://host``."""
        return f":{self.port}"


def swagger_url(base_url: str, version: str) -> str:
    """The Swagger document URL for one API version."""
    return f"{base_url.rstrip('/')}{SWAGGER_PATH.format(version=version)}"


def newest_first(versions: Iterable[str]) -> list[str]:
    """API versions newest first, dropping any that don't look like ``1.3-rev2``."""

    def key(version: Any) -> tuple[int, int, int] | None:
        try:
            head, _, revision = version.partition("-rev")
            major, _, minor = head.partition(".")
            return (int(major), int(minor), int(revision))
        except (AttributeError, TypeError, ValueError):
            return None

    ranked = [(key(version), version) for version in versions]
    return [version for k, version in sorted(((k, v) for k, v in ranked if k), reverse=True)]


def _verify(verify_ssl: bool, verify_tls: bool | None) -> bool:
    return verify_ssl if verify_tls is None else verify_tls


async def detect_api_version(
    base_url: str,
    *,
    verify_ssl: bool = True,
    timeout: float = DEFAULT_TIMEOUT,
    versions: Sequence[str] | None = None,
    client: Any = None,
    ca_pem: str | None = None,
    verify_tls: bool | None = None,
) -> str | None:
    """The newest API version ``base_url`` serves, or ``None`` if none answers.

    ``versions`` limits the candidates (default: every version this package
    speaks). ``client`` is accepted for 0.x compatibility and ignored: the
    probes use the Rust core's own HTTP client. ``verify_tls`` is an alias
    of ``verify_ssl``.
    """
    del client
    wanted = None if versions is None else newest_first(versions)
    if wanted == []:
        return None
    return await _core.detect_api_version(
        base_url, verify_tls=_verify(verify_ssl, verify_tls), ca_pem=ca_pem, timeout=timeout, versions=wanted
    )


async def detect_rest_api(
    host: str,
    *,
    ports: Sequence[int] = DEFAULT_PORTS,
    versions: Sequence[str] | None = None,
    verify_ssl: bool = True,
    timeout: float = DEFAULT_TIMEOUT,
    client: Any = None,
    ca_pem: str | None = None,
    verify_tls: bool | None = None,
) -> RestApiEndpoint | None:
    """Probe ``ports`` on ``host`` at once; the earliest port that answers wins.

    Arguments are as for :func:`detect_api_version`.
    """
    del client
    wanted = None if versions is None else newest_first(versions)
    if wanted == []:
        return None
    found = await _core.detect_rest_api(
        host,
        ports=list(ports),
        verify_tls=_verify(verify_ssl, verify_tls),
        ca_pem=ca_pem,
        timeout=timeout,
        versions=wanted,
    )
    return RestApiEndpoint(*found) if found else None
