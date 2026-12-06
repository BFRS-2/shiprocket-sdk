"""Errors raised by the SDK. They never carry request headers, so the token cannot leak through them."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal

ErrorKind = Literal["http", "timeout", "network", "redirect", "config"]


class ShiprocketError(Exception):
    """Every failure the SDK surfaces.

    ``kind`` is one of http, timeout, network, redirect, config. ``status`` and ``body`` (decoded JSON,
    text or bytes) are set for HTTP errors.
    """

    def __init__(
        self,
        kind: ErrorKind,
        message: str,
        *,
        operation_id: str | None = None,
        status: int | None = None,
        body: Any = None,
    ) -> None:
        super().__init__(message)
        self.kind = kind
        self.operation_id = operation_id
        self.status = status
        self.body = body

    def __repr__(self) -> str:
        return f"ShiprocketError(kind={self.kind!r}, operation_id={self.operation_id!r}, status={self.status!r}, message={str(self)!r})"


def redact_headers(headers: Mapping[str, str]) -> dict[str, str]:
    """Copy of headers with Authorization and cookies replaced, for debug output."""
    return {k: ("[redacted]" if k.lower() in ("authorization", "cookie", "set-cookie") else v) for k, v in headers.items()}
