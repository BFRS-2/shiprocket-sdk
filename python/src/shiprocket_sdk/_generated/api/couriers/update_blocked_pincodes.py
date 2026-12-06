from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error_update_blocked_pincodes_400 import ErrorUpdateBlockedPincodes400
from ...models.error_update_blocked_pincodes_500 import ErrorUpdateBlockedPincodes500
from ...models.update_blocked_pincodes_body import UpdateBlockedPincodesBody
from ...models.update_blocked_pincodes_response_200 import UpdateBlockedPincodesResponse200
from typing import cast



def _get_kwargs(
    *,
    body: UpdateBlockedPincodesBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/blocked-pincodes/upload",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str | None:
    if response.status_code == 200:
        response_200 = UpdateBlockedPincodesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorUpdateBlockedPincodes400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = response.text
        return response_401

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 500:
        response_500 = ErrorUpdateBlockedPincodes500.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBlockedPincodesBody,

) -> Response[Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str]:
    """ Block or unblock pincodes

     **What it does:** Blocks or unblocks delivery to the pincodes you send.

    **When to use it:** Use it to stop, or resume, deliveries to specific pincodes. See the current list
    with [`listBlockedPincodes`](/api/v1/ops/listBlockedPincodes/).

    **Cost and side effects:** Changes which pincodes couriers deliver to for your account. No wallet
    charge. Both actions can be repeated safely.

    **How to undo:** Send the same pincodes with the other action (`block` or `unblock`).

    Adds pincodes to your delivery block list, or removes them. `block` saves every valid pincode;
    invalid or duplicate entries are recorded in your Activity Logs as a downloadable CSV instead of
    failing the whole request. `unblock` is all-or-nothing: the first invalid pincode rejects the call.
    Both actions can be repeated safely for pincodes that are already blocked or already removed. The
    request body is limited to 1 MiB.

    Args:
        body (UpdateBlockedPincodesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBlockedPincodesBody,

) -> Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str | None:
    """ Block or unblock pincodes

     **What it does:** Blocks or unblocks delivery to the pincodes you send.

    **When to use it:** Use it to stop, or resume, deliveries to specific pincodes. See the current list
    with [`listBlockedPincodes`](/api/v1/ops/listBlockedPincodes/).

    **Cost and side effects:** Changes which pincodes couriers deliver to for your account. No wallet
    charge. Both actions can be repeated safely.

    **How to undo:** Send the same pincodes with the other action (`block` or `unblock`).

    Adds pincodes to your delivery block list, or removes them. `block` saves every valid pincode;
    invalid or duplicate entries are recorded in your Activity Logs as a downloadable CSV instead of
    failing the whole request. `unblock` is all-or-nothing: the first invalid pincode rejects the call.
    Both actions can be repeated safely for pincodes that are already blocked or already removed. The
    request body is limited to 1 MiB.

    Args:
        body (UpdateBlockedPincodesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBlockedPincodesBody,

) -> Response[Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str]:
    """ Block or unblock pincodes

     **What it does:** Blocks or unblocks delivery to the pincodes you send.

    **When to use it:** Use it to stop, or resume, deliveries to specific pincodes. See the current list
    with [`listBlockedPincodes`](/api/v1/ops/listBlockedPincodes/).

    **Cost and side effects:** Changes which pincodes couriers deliver to for your account. No wallet
    charge. Both actions can be repeated safely.

    **How to undo:** Send the same pincodes with the other action (`block` or `unblock`).

    Adds pincodes to your delivery block list, or removes them. `block` saves every valid pincode;
    invalid or duplicate entries are recorded in your Activity Logs as a downloadable CSV instead of
    failing the whole request. `unblock` is all-or-nothing: the first invalid pincode rejects the call.
    Both actions can be repeated safely for pincodes that are already blocked or already removed. The
    request body is limited to 1 MiB.

    Args:
        body (UpdateBlockedPincodesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBlockedPincodesBody,

) -> Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str | None:
    """ Block or unblock pincodes

     **What it does:** Blocks or unblocks delivery to the pincodes you send.

    **When to use it:** Use it to stop, or resume, deliveries to specific pincodes. See the current list
    with [`listBlockedPincodes`](/api/v1/ops/listBlockedPincodes/).

    **Cost and side effects:** Changes which pincodes couriers deliver to for your account. No wallet
    charge. Both actions can be repeated safely.

    **How to undo:** Send the same pincodes with the other action (`block` or `unblock`).

    Adds pincodes to your delivery block list, or removes them. `block` saves every valid pincode;
    invalid or duplicate entries are recorded in your Activity Logs as a downloadable CSV instead of
    failing the whole request. `unblock` is all-or-nothing: the first invalid pincode rejects the call.
    Both actions can be repeated safely for pincodes that are already blocked or already removed. The
    request body is limited to 1 MiB.

    Args:
        body (UpdateBlockedPincodesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorUpdateBlockedPincodes400 | ErrorUpdateBlockedPincodes500 | UpdateBlockedPincodesResponse200 | str
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
