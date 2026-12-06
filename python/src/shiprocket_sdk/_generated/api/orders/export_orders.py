from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.background_export import BackgroundExport
from ...models.error import Error
from ...models.order_export_request import OrderExportRequest
from typing import cast



def _get_kwargs(
    *,
    body: OrderExportRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/export",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BackgroundExport | Error | None:
    if response.status_code == 200:
        response_200 = BackgroundExport.from_dict(response.json())



        return response_200

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BackgroundExport | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrderExportRequest,

) -> Response[BackgroundExport | Error]:
    """ Export your orders

     **What it does:** Builds a CSV of all orders on your account and emails the download link to the API
    user's email address.

    **When to use it:** Use it for a full export. To read orders inside your integration, use
    [`listOrders`](/api/v1/ops/listOrders/) instead.

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    This API downloads and creates a CSV file of all the orders in your Shiprocket account and sends the
    download URL to the linked email account of the API user.

    The CSV file containing is accessible via this URL.
    No parameters are required to access this API.

    Args:
        body (OrderExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BackgroundExport | Error]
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
    body: OrderExportRequest,

) -> BackgroundExport | Error | None:
    """ Export your orders

     **What it does:** Builds a CSV of all orders on your account and emails the download link to the API
    user's email address.

    **When to use it:** Use it for a full export. To read orders inside your integration, use
    [`listOrders`](/api/v1/ops/listOrders/) instead.

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    This API downloads and creates a CSV file of all the orders in your Shiprocket account and sends the
    download URL to the linked email account of the API user.

    The CSV file containing is accessible via this URL.
    No parameters are required to access this API.

    Args:
        body (OrderExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BackgroundExport | Error
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrderExportRequest,

) -> Response[BackgroundExport | Error]:
    """ Export your orders

     **What it does:** Builds a CSV of all orders on your account and emails the download link to the API
    user's email address.

    **When to use it:** Use it for a full export. To read orders inside your integration, use
    [`listOrders`](/api/v1/ops/listOrders/) instead.

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    This API downloads and creates a CSV file of all the orders in your Shiprocket account and sends the
    download URL to the linked email account of the API user.

    The CSV file containing is accessible via this URL.
    No parameters are required to access this API.

    Args:
        body (OrderExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BackgroundExport | Error]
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
    body: OrderExportRequest,

) -> BackgroundExport | Error | None:
    """ Export your orders

     **What it does:** Builds a CSV of all orders on your account and emails the download link to the API
    user's email address.

    **When to use it:** Use it for a full export. To read orders inside your integration, use
    [`listOrders`](/api/v1/ops/listOrders/) instead.

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    This API downloads and creates a CSV file of all the orders in your Shiprocket account and sends the
    download URL to the linked email account of the API user.

    The CSV file containing is accessible via this URL.
    No parameters are required to access this API.

    Args:
        body (OrderExportRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BackgroundExport | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
