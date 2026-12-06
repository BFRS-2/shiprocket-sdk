"""No network: every test uses httpx2.MockTransport. Nothing here can reach a Shiprocket host."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path
from typing import Any, Callable

import httpx2
import pytest

import shiprocket_sdk
from shiprocket_sdk import OPERATIONS, Shiprocket, ShiprocketError

ROOT = Path(__file__).resolve().parents[2]
TOKEN = "test-token-not-real-0123456789"
SPEC = json.loads((ROOT / "spec" / "openapi.json").read_text())
SPEC_OPS = [
    (op["operationId"], method.upper(), path, (op.get("servers") or [{}])[0].get("url"))
    for path, item in SPEC["paths"].items()
    for method, op in item.items()
    if method in ("get", "post", "put", "patch", "delete")
]
WRITES = sorted(k for k, o in OPERATIONS.items() if o.method != "GET")


def snake(name: str) -> str:
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name).lower()


class Recorder:
    def __init__(self, *responses: Callable[[httpx2.Request], httpx2.Response]) -> None:
        self.responses = list(responses)
        self.requests: list[httpx2.Request] = []

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        request.read()
        self.requests.append(request)
        return self.responses[min(len(self.requests) - 1, len(self.responses) - 1)](request)


def ok(body: Any, status: int = 200) -> Callable[[httpx2.Request], httpx2.Response]:
    return lambda _req: httpx2.Response(status, json=body)


def raise_(exc: type[Exception]) -> Callable[[httpx2.Request], httpx2.Response]:
    def handler(req: httpx2.Request) -> httpx2.Response:
        raise exc("boom", request=req)

    return handler


def client(rec: Recorder, **kw: Any) -> Shiprocket:
    return Shiprocket(TOKEN, transport=httpx2.MockTransport(rec), retry_base_delay=0.001, **kw)


# --- coverage ------------------------------------------------------------------------------------


def test_75_operations_in_table_generated_modules_and_client() -> None:
    ids = sorted(o[0] for o in SPEC_OPS)
    assert len(ids) == 75
    assert sorted(OPERATIONS) == ids
    sr = Shiprocket(TOKEN)
    for op_id in ids:
        assert callable(getattr(sr, snake(op_id))), op_id
        module = __import__(OPERATIONS[op_id].module, fromlist=["sync_detailed"])
        assert callable(module.sync_detailed), op_id
        assert callable(module._get_kwargs), op_id


def test_table_matches_spec() -> None:
    for op_id, method, path, server in SPEC_OPS:
        op = OPERATIONS[op_id]
        assert (op.method, op.path, op.server) == (method, path, server), op_id


def test_version_matches_pyproject() -> None:
    meta = tomllib.loads((ROOT / "python" / "pyproject.toml").read_text())
    assert shiprocket_sdk.__version__ == meta["project"]["version"]


# --- routing and auth ----------------------------------------------------------------------------


def test_serviceability_operations_use_serviceability_host() -> None:
    rec = Recorder(ok({}))
    sr = client(rec)
    sr.list_blocked_pincodes()
    sr.list_countries()
    assert str(rec.requests[0].url).startswith("https://serviceability.shiprocket.in/v1/external/block-pincodes/get")
    assert str(rec.requests[1].url) == "https://apiv2.shiprocket.in/v1/external/countries"
    assert sorted(k for k, o in OPERATIONS.items() if o.server) == ["listBlockedPincodes", "updateBlockedPincodes"]


def test_bearer_and_user_agent_and_login_without_authorization() -> None:
    rec = Recorder(ok({"token": "x"}))
    sr = client(rec)
    sr.list_countries()
    assert rec.requests[0].headers["authorization"] == f"Bearer {TOKEN}"
    assert rec.requests[0].headers["user-agent"] == f"shiprocket-sdk-python/{shiprocket_sdk.__version__}"
    sr.generate_auth_token(body={"email": "api-user@example.com", "password": "p"})
    assert str(rec.requests[1].url) == "https://apiv2.shiprocket.in/v1/external/auth/login"
    assert "authorization" not in rec.requests[1].headers


def test_token_never_in_errors_repr_or_debug() -> None:
    events: list[dict[str, Any]] = []
    rec = Recorder(ok({"message": "Unauthenticated."}, 401))
    sr = client(rec, debug=events.append)
    with pytest.raises(ShiprocketError) as info:
        sr.list_countries()
    err = info.value
    assert (err.kind, err.status, err.body) == ("http", 401, {"message": "Unauthenticated."})
    dump = "\n".join([str(err), repr(err), repr(sr), json.dumps(events), repr(sr._http.auth)])
    assert TOKEN not in dump
    assert "[redacted]" in json.dumps(events)


@pytest.mark.parametrize(("exc", "kind"), [(httpx2.ConnectError, "network"), (httpx2.ReadTimeout, "timeout")])
def test_transport_error_does_not_chain_the_request(exc: type[Exception], kind: str) -> None:
    # The httpx exception carries .request with "Authorization: Bearer <token>"; it must not be reachable.
    def handler(req: httpx2.Request) -> httpx2.Response:
        raise exc(f"boom {req.headers['authorization']}", request=req)

    with pytest.raises(ShiprocketError) as info:
        client(Recorder(handler), max_retries=0).list_countries()
    err = info.value
    assert err.kind == kind
    assert err.__cause__ is None
    assert err.__context__ is None
    assert exc.__name__ in str(err)
    dump = "\n".join([str(err), repr(err), repr(err.args), repr(vars(err))])
    assert TOKEN not in dump
    assert "Bearer [redacted]" in str(err)


def test_redirect_not_followed() -> None:
    rec = Recorder(lambda r: httpx2.Response(302, headers={"Location": "https://example.com/x"}))
    with pytest.raises(ShiprocketError) as info:
        client(rec).list_countries()
    assert info.value.kind == "redirect"
    assert len(rec.requests) == 1


# --- mocked calls --------------------------------------------------------------------------------


def test_get_returns_decoded_json() -> None:
    rec = Recorder(ok({"data": [{"id": 99, "name": "India", "iso_code_2": "IN"}]}))
    assert client(rec).list_countries() == {"data": [{"id": 99, "name": "India", "iso_code_2": "IN"}]}
    assert rec.requests[0].method == "GET"


def test_get_with_path_parameter() -> None:
    rec = Recorder(ok({"data": {}}))
    client(rec).get_order(id=123)
    assert str(rec.requests[0].url).startswith("https://apiv2.shiprocket.in/v1/external/orders/show/123")


def test_write_sends_json_body_from_dict() -> None:
    rec = Recorder(ok({"ok": True}))
    assert client(rec).cancel_orders(body={"ids": [111, 222]}) == {"ok": True}
    req = rec.requests[0]
    assert (req.method, str(req.url)) == ("POST", "https://apiv2.shiprocket.in/v1/external/orders/cancel")
    assert req.headers["content-type"] == "application/json"
    assert json.loads(req.content) == {"ids": [111, 222]}


def test_multipart_upload_from_dict() -> None:
    rec = Recorder(ok({"id": 1}))
    client(rec).import_orders(body={"file": b"order_id,sku\nA-1,S1\n"})
    req = rec.requests[0]
    assert req.headers["content-type"].startswith("multipart/form-data")
    assert b"A-1,S1" in req.content


def test_text_plain_and_csv_bodies_returned_as_text() -> None:
    rec = Recorder(
        lambda r: httpx2.Response(200, text="logged out", headers={"Content-Type": "text/plain"}),
        lambda r: httpx2.Response(200, text="sku,name\nA,B\n", headers={"Content-Type": "text/csv"}),
    )
    sr = client(rec)
    assert sr.revoke_auth_token() == "logged out"
    assert sr.get_product_import_sample() == "sku,name\nA,B\n"


# --- retries -------------------------------------------------------------------------------------


def rate_limited(retry_after: str | None = None) -> Callable[[httpx2.Request], httpx2.Response]:
    headers = {} if retry_after is None else {"Retry-After": retry_after}
    return lambda _req: httpx2.Response(429, json={}, headers=headers)


def test_get_retried_on_503_429_with_retry_after_and_connect_error() -> None:
    rec = Recorder(ok({}, 503), rate_limited("0"), raise_(httpx2.ConnectError), ok({"ok": 1}))
    assert client(rec, max_retries=3).list_countries() == {"ok": 1}
    assert len(rec.requests) == 4


def test_429_without_retry_after_not_retried_and_says_wait_60s() -> None:
    rec = Recorder(rate_limited(), ok({"ok": 1}))
    with pytest.raises(ShiprocketError) as info:
        client(rec).list_countries()
    assert info.value.status == 429
    assert "wait 60 s" in str(info.value)
    assert len(rec.requests) == 1


def test_429_with_retry_after_over_60s_not_retried() -> None:
    rec = Recorder(rate_limited("61"), ok({"ok": 1}))
    with pytest.raises(ShiprocketError) as info:
        client(rec).list_countries()
    assert info.value.status == 429
    assert "Retry-After: 61 s" in str(info.value)
    assert len(rec.requests) == 1


def test_429_not_retried_once_budget_spent() -> None:
    rec = Recorder(rate_limited("0"), ok({"ok": 1}))
    with pytest.raises(ShiprocketError):
        client(rec, max_retries=0).list_countries()
    assert len(rec.requests) == 1


def test_429_retry_after_60_waits_60s(monkeypatch: pytest.MonkeyPatch) -> None:
    slept: list[float] = []
    monkeypatch.setattr("shiprocket_sdk.client.time.sleep", slept.append)
    rec = Recorder(rate_limited("60"), ok({"ok": 1}))
    assert client(rec).list_countries() == {"ok": 1}
    assert slept == [60.0]


def test_write_not_retried_on_429_with_retry_after() -> None:
    rec = Recorder(rate_limited("0"), ok({}))
    with pytest.raises(ShiprocketError) as info:
        client(rec).cancel_shipments(body={"awbs": ["1"]})
    assert info.value.status == 429
    assert len(rec.requests) == 1


def test_there_are_43_writes() -> None:
    assert len(WRITES) == 43


@pytest.mark.parametrize("op_id", WRITES)
def test_write_never_retried_on_5xx(op_id: str) -> None:
    rec = Recorder(ok({"message": "unavailable"}, 503))
    sr = client(rec)
    op = OPERATIONS[op_id]
    module = __import__(op.module, fromlist=["_get_kwargs"])
    from typing import get_type_hints

    hints = get_type_hints(module._get_kwargs)
    kwargs: dict[str, Any] = {}
    for name, typ in hints.items():
        if name == "return":
            continue
        if name == "body":
            kwargs["body"] = {"file": b"x"} if hasattr(typ, "to_multipart") else {}
    # required path parameters are positional-or-keyword without defaults
    import inspect

    for name, p in inspect.signature(module._get_kwargs).parameters.items():
        if name != "body" and p.default is inspect.Parameter.empty:
            kwargs[name] = 1
    with pytest.raises(ShiprocketError) as info:
        getattr(sr, snake(op_id))(**kwargs)
    assert info.value.status == 503
    assert len(rec.requests) == 1


def test_non_idempotent_write_not_retried_on_timeout_or_network_error() -> None:
    assert OPERATIONS["cancelShipments"].idempotent is False
    for exc, kind in ((httpx2.ReadTimeout, "timeout"), (httpx2.ConnectError, "network")):
        rec = Recorder(raise_(exc), ok({}))
        with pytest.raises(ShiprocketError) as info:
            client(rec).cancel_shipments(body={"awbs": ["1"]})
        assert info.value.kind == kind
        assert len(rec.requests) == 1


def test_write_may_opt_in_to_retries_per_call() -> None:
    rec = Recorder(ok({}, 503), ok({"order_id": 1}))
    assert client(rec).create_order(body={"order_id": "A-1"}, retries=1) == {"order_id": 1}
    assert len(rec.requests) == 2
    assert rec.requests[0].content == rec.requests[1].content


def test_package_license_is_the_repo_license() -> None:
    assert (ROOT / "python" / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes()
