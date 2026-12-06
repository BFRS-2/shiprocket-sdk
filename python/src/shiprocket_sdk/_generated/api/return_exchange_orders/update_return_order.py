from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_validation import ErrorValidation
from ...models.update_return_order_body import UpdateReturnOrderBody
from ...models.update_return_order_response_200 import UpdateReturnOrderResponse200
from typing import cast



def _get_kwargs(
    *,
    body: UpdateReturnOrderBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/edit",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorValidation | UpdateReturnOrderResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateReturnOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = ErrorValidation.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorValidation | UpdateReturnOrderResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateReturnOrderBody,

) -> Response[Error | ErrorValidation | UpdateReturnOrderResponse200]:
    """ Update Return Order

     **What it does:** Updates an existing return order; the fields you send depend on `action`.

    **When to use it:** Use it to correct a return order. Read it with
    [`listReturnOrders`](/api/v1/ops/listReturnOrders/) first.

    **Cost and side effects:** Changes the return order. No wallet charge. A failure can still answer
    `200`, with `success: false`.

    **How to undo:** Send the request again with the previous values.

    Use this API to update your return orders. Please specify the parameters based on the "action" key.

    Args:
        body (UpdateReturnOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorValidation | UpdateReturnOrderResponse200]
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
    body: UpdateReturnOrderBody,

) -> Error | ErrorValidation | UpdateReturnOrderResponse200 | None:
    """ Update Return Order

     **What it does:** Updates an existing return order; the fields you send depend on `action`.

    **When to use it:** Use it to correct a return order. Read it with
    [`listReturnOrders`](/api/v1/ops/listReturnOrders/) first.

    **Cost and side effects:** Changes the return order. No wallet charge. A failure can still answer
    `200`, with `success: false`.

    **How to undo:** Send the request again with the previous values.

    Use this API to update your return orders. Please specify the parameters based on the "action" key.

    Args:
        body (UpdateReturnOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorValidation | UpdateReturnOrderResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateReturnOrderBody,

) -> Response[Error | ErrorValidation | UpdateReturnOrderResponse200]:
    """ Update Return Order

     **What it does:** Updates an existing return order; the fields you send depend on `action`.

    **When to use it:** Use it to correct a return order. Read it with
    [`listReturnOrders`](/api/v1/ops/listReturnOrders/) first.

    **Cost and side effects:** Changes the return order. No wallet charge. A failure can still answer
    `200`, with `success: false`.

    **How to undo:** Send the request again with the previous values.

    Use this API to update your return orders. Please specify the parameters based on the "action" key.

    Args:
        body (UpdateReturnOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorValidation | UpdateReturnOrderResponse200]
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
    body: UpdateReturnOrderBody,

) -> Error | ErrorValidation | UpdateReturnOrderResponse200 | None:
    """ Update Return Order

     **What it does:** Updates an existing return order; the fields you send depend on `action`.

    **When to use it:** Use it to correct a return order. Read it with
    [`listReturnOrders`](/api/v1/ops/listReturnOrders/) first.

    **Cost and side effects:** Changes the return order. No wallet charge. A failure can still answer
    `200`, with `success: false`.

    **How to undo:** Send the request again with the previous values.

    Use this API to update your return orders. Please specify the parameters based on the "action" key.

    Args:
        body (UpdateReturnOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorValidation | UpdateReturnOrderResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
