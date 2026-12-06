from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_update_international_order_400 import ErrorUpdateInternationalOrder400
from ...models.error_validation import ErrorValidation
from ...models.update_international_order_body import UpdateInternationalOrderBody
from ...models.update_international_order_response_200 import UpdateInternationalOrderResponse200
from typing import cast



def _get_kwargs(
    *,
    body: UpdateInternationalOrderBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/international/orders/update/adhoc",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateInternationalOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorUpdateInternationalOrder400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInternationalOrderBody,

) -> Response[Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200]:
    """ Update order

     **What it does:** Changes the items of an existing international order: quantities, tax, discount,
    added or removed products.

    **When to use it:** Use it before an AWB is assigned (before Ready to Ship). Read the current order
    with [`getOrder`](/api/v1/ops/getOrder/) first.

    **Cost and side effects:** Changes the order. No wallet charge.

    **How to undo:** Send the request again with the previous values.

    Use this API to update your orders. You have to pass all the required params at the minimum to
    create a quick custom order. You can add additional parameters as per your preference.

    You can update only the order_items details before assigning the AWB (before Ready to Ship status).
    You can only update these key-value pairs i.e increase/decrease the quantity, update tax/discount,
    add/remove product items. Some params specific to international order are.

    Args:
        body (UpdateInternationalOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200]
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
    body: UpdateInternationalOrderBody,

) -> Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200 | None:
    """ Update order

     **What it does:** Changes the items of an existing international order: quantities, tax, discount,
    added or removed products.

    **When to use it:** Use it before an AWB is assigned (before Ready to Ship). Read the current order
    with [`getOrder`](/api/v1/ops/getOrder/) first.

    **Cost and side effects:** Changes the order. No wallet charge.

    **How to undo:** Send the request again with the previous values.

    Use this API to update your orders. You have to pass all the required params at the minimum to
    create a quick custom order. You can add additional parameters as per your preference.

    You can update only the order_items details before assigning the AWB (before Ready to Ship status).
    You can only update these key-value pairs i.e increase/decrease the quantity, update tax/discount,
    add/remove product items. Some params specific to international order are.

    Args:
        body (UpdateInternationalOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInternationalOrderBody,

) -> Response[Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200]:
    """ Update order

     **What it does:** Changes the items of an existing international order: quantities, tax, discount,
    added or removed products.

    **When to use it:** Use it before an AWB is assigned (before Ready to Ship). Read the current order
    with [`getOrder`](/api/v1/ops/getOrder/) first.

    **Cost and side effects:** Changes the order. No wallet charge.

    **How to undo:** Send the request again with the previous values.

    Use this API to update your orders. You have to pass all the required params at the minimum to
    create a quick custom order. You can add additional parameters as per your preference.

    You can update only the order_items details before assigning the AWB (before Ready to Ship status).
    You can only update these key-value pairs i.e increase/decrease the quantity, update tax/discount,
    add/remove product items. Some params specific to international order are.

    Args:
        body (UpdateInternationalOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200]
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
    body: UpdateInternationalOrderBody,

) -> Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200 | None:
    """ Update order

     **What it does:** Changes the items of an existing international order: quantities, tax, discount,
    added or removed products.

    **When to use it:** Use it before an AWB is assigned (before Ready to Ship). Read the current order
    with [`getOrder`](/api/v1/ops/getOrder/) first.

    **Cost and side effects:** Changes the order. No wallet charge.

    **How to undo:** Send the request again with the previous values.

    Use this API to update your orders. You have to pass all the required params at the minimum to
    create a quick custom order. You can add additional parameters as per your preference.

    You can update only the order_items details before assigning the AWB (before Ready to Ship status).
    You can only update these key-value pairs i.e increase/decrease the quantity, update tax/discount,
    add/remove product items. Some params specific to international order are.

    Args:
        body (UpdateInternationalOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorUpdateInternationalOrder400 | ErrorValidation | UpdateInternationalOrderResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
