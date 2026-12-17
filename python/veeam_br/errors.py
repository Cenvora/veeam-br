"""Exceptions raised by veeam_br. All derive from VeeamError."""

from __future__ import annotations


class VeeamError(Exception):
    """Base class for every error the SDK raises."""


class ArgumentError(VeeamError, TypeError):
    """Unknown operation or parameter, or a missing required argument."""


class NotInVersionError(VeeamError):
    """The operation or parameter needs a newer API version than the server speaks."""


class UnsupportedError(VeeamError):
    """The operation exists but this SDK cannot call it yet (binary or multipart)."""


class TransportError(VeeamError):
    """The server could not be reached, or its API version could not be detected."""


class AuthError(VeeamError, PermissionError):
    """Login or token refresh was rejected."""

    def __init__(self, message: str, status: int) -> None:
        super().__init__(message)
        self.status = status


class SessionError(VeeamError, PermissionError):
    """The server rejected a request even after a fresh login (session revoked)."""

    def __init__(self, message: str, status: int = 401) -> None:
        super().__init__(message)
        self.status = status


class ApiError(VeeamError):
    """The server answered with an error status."""

    def __init__(self, message: str, status: int, code: str) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
