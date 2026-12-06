from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_generate_invoice_400 import ErrorGenerateInvoice400
from ...models.error_minimal import ErrorMinimal
from ...models.generate_invoice_body import GenerateInvoiceBody
from ...models.generate_invoice_response_200 import GenerateInvoiceResponse200
from typing import cast



def _get_kwargs(
    *,
    body: GenerateInvoiceBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/print/invoice",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200 | None:
    if response.status_code == 200:
        response_200 = GenerateInvoiceResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorGenerateInvoice400.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = ErrorMinimal.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateInvoiceBody,

) -> Response[Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200]:
    """ Generate Invoice

     **What it does:** Generates the invoice PDF for orders and returns its URL.

    **When to use it:** Use it when you need the invoice for one or more Shiprocket order ids.

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    Use this API to generate the invoice for your order by passing the respective Shiprocket order ids.

    The generated invoice URL is displayed as a response.
    Multiple ids can be passed together as an array.

    **Note**
    - Order ids must be passed as an array.

    Args:
        body (GenerateInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200]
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
    body: GenerateInvoiceBody,

) -> Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200 | None:
    """ Generate Invoice

     **What it does:** Generates the invoice PDF for orders and returns its URL.

    **When to use it:** Use it when you need the invoice for one or more Shiprocket order ids.

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    Use this API to generate the invoice for your order by passing the respective Shiprocket order ids.

    The generated invoice URL is displayed as a response.
    Multiple ids can be passed together as an array.

    **Note**
    - Order ids must be passed as an array.

    Args:
        body (GenerateInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateInvoiceBody,

) -> Response[Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200]:
    """ Generate Invoice

     **What it does:** Generates the invoice PDF for orders and returns its URL.

    **When to use it:** Use it when you need the invoice for one or more Shiprocket order ids.

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    Use this API to generate the invoice for your order by passing the respective Shiprocket order ids.

    The generated invoice URL is displayed as a response.
    Multiple ids can be passed together as an array.

    **Note**
    - Order ids must be passed as an array.

    Args:
        body (GenerateInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200]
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
    body: GenerateInvoiceBody,

) -> Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200 | None:
    """ Generate Invoice

     **What it does:** Generates the invoice PDF for orders and returns its URL.

    **When to use it:** Use it when you need the invoice for one or more Shiprocket order ids.

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    Use this API to generate the invoice for your order by passing the respective Shiprocket order ids.

    The generated invoice URL is displayed as a response.
    Multiple ids can be passed together as an array.

    **Note**
    - Order ids must be passed as an array.

    Args:
        body (GenerateInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGenerateInvoice400 | ErrorMinimal | GenerateInvoiceResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
