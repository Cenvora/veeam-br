"""Find a VBR server's REST API before logging in.

Both functions are best effort: they return ``None`` when nothing answers,
and raise only for bad arguments (``ArgumentError``).
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import NamedTuple

from . import _core

DEFAULT_PORTS: tuple[int, ...] = (443, 9419)
"""VBR 12.3+ serves REST on 443; 9419 is the legacy port."""


class RestApiEndpoint(NamedTuple):
    """Where the REST API answered: the port and the newest version it serves."""

    port: int
    api_version: str

    @property
    def base_url_suffix(self) -> str:
        """``":{port}"``, to append to ``https://host``."""
        return f":{self.port}"


async def detect_api_version(
    base_url: str,
    *,
    verify_tls: bool = True,
    ca_pem: str | None = None,
    timeout: float = 8.0,
) -> str | None:
    """The newest API version ``base_url`` serves, or ``None`` if none answers."""
    return await _core.detect_api_version(base_url, verify_tls=verify_tls, ca_pem=ca_pem, timeout=timeout)


async def detect_rest_api(
    host: str,
    *,
    ports: Sequence[int] = DEFAULT_PORTS,
    verify_tls: bool = True,
    ca_pem: str | None = None,
    timeout: float = 8.0,
) -> RestApiEndpoint | None:
    """Probe ``ports`` on ``host`` at once; the earliest port that answers wins."""
    found = await _core.detect_rest_api(
        host, ports=list(ports), verify_tls=verify_tls, ca_pem=ca_pem, timeout=timeout
    )
    return RestApiEndpoint(*found) if found else None
