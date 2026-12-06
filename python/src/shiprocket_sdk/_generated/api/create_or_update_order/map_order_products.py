from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_map_order_products_400 import ErrorMapOrderProducts400
from ...models.map_order_products_body import MapOrderProductsBody
from ...models.map_order_products_response_200_item import MapOrderProductsResponse200Item
from typing import cast



def _get_kwargs(
    *,
    body: MapOrderProductsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/orders/mapping",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = MapOrderProductsResponse200Item.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ErrorMapOrderProducts400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MapOrderProductsBody,

) -> Response[Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item]]:
    """ Map Unmapped Products

     **What it does:** Maps unmapped inventory products.

    **When to use it:** Use it when products are still unmapped. Inventory sync must be on.

    **Cost and side effects:** Changes product mapping on your account. No wallet charge. What a repeat
    of the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API maps your unmapped inventory products.

    **Note:**
    - Products must be unmapped to run this API successfully.
    - Inventory sync must be turned on to use this API.

    Args:
        body (MapOrderProductsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item]]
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
    body: MapOrderProductsBody,

) -> Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item] | None:
    """ Map Unmapped Products

     **What it does:** Maps unmapped inventory products.

    **When to use it:** Use it when products are still unmapped. Inventory sync must be on.

    **Cost and side effects:** Changes product mapping on your account. No wallet charge. What a repeat
    of the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API maps your unmapped inventory products.

    **Note:**
    - Products must be unmapped to run this API successfully.
    - Inventory sync must be turned on to use this API.

    Args:
        body (MapOrderProductsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item]
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MapOrderProductsBody,

) -> Response[Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item]]:
    """ Map Unmapped Products

     **What it does:** Maps unmapped inventory products.

    **When to use it:** Use it when products are still unmapped. Inventory sync must be on.

    **Cost and side effects:** Changes product mapping on your account. No wallet charge. What a repeat
    of the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API maps your unmapped inventory products.

    **Note:**
    - Products must be unmapped to run this API successfully.
    - Inventory sync must be turned on to use this API.

    Args:
        body (MapOrderProductsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item]]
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
    body: MapOrderProductsBody,

) -> Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item] | None:
    """ Map Unmapped Products

     **What it does:** Maps unmapped inventory products.

    **When to use it:** Use it when products are still unmapped. Inventory sync must be on.

    **Cost and side effects:** Changes product mapping on your account. No wallet charge. What a repeat
    of the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API maps your unmapped inventory products.

    **Note:**
    - Products must be unmapped to run this API successfully.
    - Inventory sync must be turned on to use this API.

    Args:
        body (MapOrderProductsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMapOrderProducts400 | list[MapOrderProductsResponse200Item]
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
