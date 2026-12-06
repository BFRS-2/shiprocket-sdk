from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_exchange_order_body import CreateExchangeOrderBody
from ...models.create_exchange_order_response_200 import CreateExchangeOrderResponse200
from ...models.error import Error
from ...models.error_validation import ErrorValidation
from typing import cast



def _get_kwargs(
    *,
    body: CreateExchangeOrderBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/create/exchange",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateExchangeOrderResponse200 | Error | ErrorValidation | None:
    if response.status_code == 200:
        response_200 = CreateExchangeOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = ErrorValidation.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateExchangeOrderResponse200 | Error | ErrorValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateExchangeOrderBody,

) -> Response[CreateExchangeOrderResponse200 | Error | ErrorValidation]:
    """ Create Exchange Order

     **What it does:** Creates an exchange order for a buyer who needs an item replaced.

    **When to use it:** Use it for a size mismatch, a wrong product or a defective product.

    **Cost and side effects:** Creates an exchange order. It can assign an AWB (the response then
    carries `awb_code`), and an assigned AWB is charged to your wallet ([wallet costs](/guides/rate-
    limits-and-retries/#no-test-environment)). What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a new exchange order in your Shiprocket panel. Exchange orders are created in
    case the buyer needs to replace an item due to reasons such as size mismatch, wrong product
    received, or defective product. This API helps sellers seamlessly process exchange requests while
    ensuring the correct quality checks and logistics handling

    Args:
        body (CreateExchangeOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateExchangeOrderResponse200 | Error | ErrorValidation]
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
    body: CreateExchangeOrderBody,

) -> CreateExchangeOrderResponse200 | Error | ErrorValidation | None:
    """ Create Exchange Order

     **What it does:** Creates an exchange order for a buyer who needs an item replaced.

    **When to use it:** Use it for a size mismatch, a wrong product or a defective product.

    **Cost and side effects:** Creates an exchange order. It can assign an AWB (the response then
    carries `awb_code`), and an assigned AWB is charged to your wallet ([wallet costs](/guides/rate-
    limits-and-retries/#no-test-environment)). What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a new exchange order in your Shiprocket panel. Exchange orders are created in
    case the buyer needs to replace an item due to reasons such as size mismatch, wrong product
    received, or defective product. This API helps sellers seamlessly process exchange requests while
    ensuring the correct quality checks and logistics handling

    Args:
        body (CreateExchangeOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateExchangeOrderResponse200 | Error | ErrorValidation
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateExchangeOrderBody,

) -> Response[CreateExchangeOrderResponse200 | Error | ErrorValidation]:
    """ Create Exchange Order

     **What it does:** Creates an exchange order for a buyer who needs an item replaced.

    **When to use it:** Use it for a size mismatch, a wrong product or a defective product.

    **Cost and side effects:** Creates an exchange order. It can assign an AWB (the response then
    carries `awb_code`), and an assigned AWB is charged to your wallet ([wallet costs](/guides/rate-
    limits-and-retries/#no-test-environment)). What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a new exchange order in your Shiprocket panel. Exchange orders are created in
    case the buyer needs to replace an item due to reasons such as size mismatch, wrong product
    received, or defective product. This API helps sellers seamlessly process exchange requests while
    ensuring the correct quality checks and logistics handling

    Args:
        body (CreateExchangeOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateExchangeOrderResponse200 | Error | ErrorValidation]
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
    body: CreateExchangeOrderBody,

) -> CreateExchangeOrderResponse200 | Error | ErrorValidation | None:
    """ Create Exchange Order

     **What it does:** Creates an exchange order for a buyer who needs an item replaced.

    **When to use it:** Use it for a size mismatch, a wrong product or a defective product.

    **Cost and side effects:** Creates an exchange order. It can assign an AWB (the response then
    carries `awb_code`), and an assigned AWB is charged to your wallet ([wallet costs](/guides/rate-
    limits-and-retries/#no-test-environment)). What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a new exchange order in your Shiprocket panel. Exchange orders are created in
    case the buyer needs to replace an item due to reasons such as size mismatch, wrong product
    received, or defective product. This API helps sellers seamlessly process exchange requests while
    ensuring the correct quality checks and logistics handling

    Args:
        body (CreateExchangeOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateExchangeOrderResponse200 | Error | ErrorValidation
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
