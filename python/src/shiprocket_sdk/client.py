"""Hand-written wrapper around the generated code (_generated/, _operations.py).

Owns: base URL + per-operation server routing, Bearer auth, timeout, User-Agent, GET-only retries,
no redirects, typed errors. Request building (paths, query, bodies) comes from the generated modules.
"""

from __future__ import annotations

import datetime
import email.utils
import importlib
import json
import math
import random
import re
import time
from collections.abc import Callable, Generator, Mapping
from typing import Any, get_type_hints
from urllib.parse import urlsplit

import httpx2

from ._operations import DEFAULT_BASE_URL, OPERATIONS, Operation, _Operations
from ._version import __version__
from .errors import ErrorKind, ShiprocketError, redact_headers

SERVICEABILITY_BASE_URL = "https://serviceability.shiprocket.in/v1/external"
RETRY_STATUS = frozenset({429, 500, 502, 503, 504})
MAX_RETRY_AFTER = 60.0
"""Longest Retry-After (seconds) the SDK waits on a 429 before retrying by itself."""
USER_AGENT = f"shiprocket-sdk-python/{__version__}"


class _BearerAuth(httpx2.Auth):
    """Adds the token only for the trusted hosts; the token never appears in repr()."""

    def __init__(self, token: str, trusted_hosts: frozenset[str]) -> None:
        self._token = token
        self._trusted = trusted_hosts

    def __repr__(self) -> str:
        return "_BearerAuth([redacted])"

    def auth_flow(self, request: httpx2.Request) -> Generator[httpx2.Request, httpx2.Response, None]:
        if request.url.host not in self._trusted:
            raise ShiprocketError("config", f"refusing to send the token to {request.url.host}")
        request.headers["Authorization"] = f"Bearer {self._token}"
        yield request


class _RawJsonBody:
    """Lets callers pass a plain dict where the generated function expects a model."""

    def __init__(self, data: Mapping[str, Any]) -> None:
        self._data = dict(data)

    def to_dict(self) -> dict[str, Any]:
        return self._data


def _host(url: str) -> str:
    return urlsplit(url).hostname or ""


class Shiprocket(_Operations):
    """Shiprocket API client. One instance per token.

    >>> sr = Shiprocket(token=os.environ["SHIPROCKET_TOKEN"])
    >>> countries = sr.list_countries()

    Every operation in the spec is a method named after its operationId in snake_case
    (``createOrder`` -> ``create_order``). GET operations are retried on 429, 5xx, timeouts and
    connection errors, and on 429 only when ``Retry-After`` is at most 60 s (a 429 without it, or asking for
    longer, is raised at once: wait 60 s or ``Retry-After``). Writes are never retried unless the call passes
    ``retries=n``.
    """

    def __init__(
        self,
        token: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        serviceability_base_url: str = SERVICEABILITY_BASE_URL,
        timeout: float = 30.0,
        max_retries: int = 2,
        retry_base_delay: float = 0.5,
        transport: httpx2.BaseTransport | None = None,
        debug: Callable[[dict[str, Any]], None] | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._serviceability_base_url = serviceability_base_url.rstrip("/")
        trusted = frozenset({_host(self._base_url), _host(self._serviceability_base_url)})
        self._max_retries = max_retries
        self._retry_base_delay = retry_base_delay
        self._debug = debug
        common: dict[str, Any] = {
            "timeout": timeout,
            "follow_redirects": False,
            "headers": {"User-Agent": USER_AGENT},
            "transport": transport,
        }
        auth = _BearerAuth(token, trusted) if token else None
        self._http = httpx2.Client(auth=auth, **common)
        self._http_noauth = httpx2.Client(**common)

    def __repr__(self) -> str:
        return f"Shiprocket(base_url={self._base_url!r}, token=[redacted])"

    def close(self) -> None:
        self._http.close()
        self._http_noauth.close()

    def __enter__(self) -> Shiprocket:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    @staticmethod
    def operation(operation_id: str) -> Operation:
        """Static description of an operation (method, path, server, auth, idempotent)."""
        return OPERATIONS[operation_id]

    def _call(self, operation_id: str, kwargs: dict[str, Any]) -> Any:
        op = OPERATIONS[operation_id]
        kwargs = dict(kwargs)
        retries = kwargs.pop("retries", None)
        timeout = kwargs.pop("timeout", None)
        module = importlib.import_module(op.module)
        body = kwargs.get("body")
        if isinstance(body, Mapping):
            kwargs["body"] = self._coerce_body(module, body)
        request = module._get_kwargs(**kwargs)
        base = self._serviceability_base_url if op.server else self._base_url
        request["url"] = base + request["url"]
        if timeout is not None:
            request["timeout"] = timeout
        budget = (self._max_retries if retries is None else retries) if op.method == "GET" else (retries or 0)
        client = self._http if op.auth else self._http_noauth
        return self._send(op, client, request, budget)

    @staticmethod
    def _coerce_body(module: Any, body: Mapping[str, Any]) -> Any:
        model = get_type_hints(module._get_kwargs)["body"]
        if hasattr(model, "to_multipart"):
            return model.from_dict(body)
        return _RawJsonBody(body)

    def _send(self, op: Operation, client: httpx2.Client, request: dict[str, Any], retries: int) -> Any:
        attempt = 0
        while True:
            attempt += 1
            last = attempt > retries
            event: dict[str, Any] = {"operation_id": op.operation_id, "attempt": attempt, "method": op.method}
            failure: tuple[ErrorKind, str] | None = None
            try:
                response = client.request(**request)
            except httpx2.TimeoutException as exc:
                self._emit(event, error="timeout")
                failure = ("timeout", f"{op.operation_id} timed out ({_describe(exc)})")
            except httpx2.TransportError as exc:
                self._emit(event, error="network")
                failure = ("network", f"{op.operation_id}: network error ({_describe(exc)})")
            else:
                event.update(url=str(response.request.url), headers=redact_headers(response.request.headers))
                self._emit(event, status=response.status_code)
                if 300 <= response.status_code < 400:
                    raise ShiprocketError(
                        "redirect",
                        f"{op.operation_id}: redirect not followed (HTTP {response.status_code})",
                        operation_id=op.operation_id,
                        status=response.status_code,
                    )
                retry_after = response.headers.get("retry-after")
                if response.status_code in RETRY_STATUS and not last:
                    # 429: only when the server says how long to wait, and only up to 60 s. Anything else is surfaced.
                    delay = _retry_after_429(retry_after) if response.status_code == 429 else self._backoff(attempt, retry_after)
                    if delay is not None:
                        time.sleep(delay)
                        continue
                if response.status_code >= 400:
                    message = f"{op.operation_id} failed with HTTP {response.status_code}"
                    if response.status_code == 429:
                        message = f"{op.operation_id} failed with HTTP 429 (rate limited). {_rate_limit_hint(retry_after)}"
                    raise ShiprocketError(
                        "http",
                        message,
                        operation_id=op.operation_id,
                        status=response.status_code,
                        body=_decode(response),
                    )
                return _decode(response)
            # Raised outside the except block and `from None`: the httpx exception carries the request (and its
            # Authorization header), so it must not be reachable through __cause__ or __context__.
            assert failure is not None
            if last:
                raise ShiprocketError(failure[0], failure[1], operation_id=op.operation_id) from None
            time.sleep(self._backoff(attempt, None))

    def _backoff(self, attempt: int, retry_after: str | None) -> float:
        if retry_after is not None:
            try:
                return min(max(float(retry_after), 0.0), 30.0)
            except ValueError:
                pass
        base = min(self._retry_base_delay * 2 ** (attempt - 1), 8.0)
        return base / 2 + random.random() * base / 2

    def _emit(self, event: dict[str, Any], **extra: Any) -> None:
        if self._debug is not None:
            self._debug({**event, **extra})


def _parse_retry_after(value: str | None) -> float | None:
    """Retry-After in seconds (delta-seconds or HTTP date), or None when absent or unparseable."""
    if value is None or not value.strip():
        return None
    try:
        seconds = float(value)
    except ValueError:
        try:
            when = email.utils.parsedate_to_datetime(value)
        except (TypeError, ValueError):
            return None
        if when.tzinfo is None:
            when = when.replace(tzinfo=datetime.timezone.utc)
        return max(0.0, (when - datetime.datetime.now(datetime.timezone.utc)).total_seconds())
    return seconds if math.isfinite(seconds) and seconds >= 0 else None


def _retry_after_429(value: str | None) -> float | None:
    """Delay before retrying a 429: Retry-After when present and <= 60 s, else None (do not retry)."""
    seconds = _parse_retry_after(value)
    return seconds if seconds is not None and seconds <= MAX_RETRY_AFTER else None


def _rate_limit_hint(value: str | None) -> str:
    seconds = _parse_retry_after(value)
    if seconds is None:
        return "No Retry-After header: wait 60 s before calling again; an earlier retry is refused again."
    return f"Retry-After: {math.ceil(seconds)} s; wait that long before calling again."


_BEARER = re.compile(r"(?i)bearer\s+[^\s'\",;]+")


def _describe(exc: BaseException) -> str:
    """Exception type and message only, with any Bearer credential removed. Never the exception object itself."""
    return f"{type(exc).__name__}: {_BEARER.sub('Bearer [redacted]', str(exc))}"


def _decode(response: httpx2.Response) -> Any:
    """JSON when it parses, text for text/*, else bytes. Never a generated model (see README)."""
    ctype = response.headers.get("content-type", "").split(";")[0].strip().lower()
    if not response.content:
        return None
    if ctype.endswith("json") or ctype == "":
        try:
            return response.json()
        except (json.JSONDecodeError, UnicodeDecodeError):
            pass
    if ctype.startswith("text/") or ctype.endswith("json") or ctype == "":
        return response.text
    return response.content
