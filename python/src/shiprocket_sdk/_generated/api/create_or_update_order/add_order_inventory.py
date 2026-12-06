from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_order_inventory_response_200_item import AddOrderInventoryResponse200Item
from ...models.order_inventory_update import OrderInventoryUpdate
from typing import cast



def _get_kwargs(
    *,
    body: OrderInventoryUpdate,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/orders/fulfill",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> list[AddOrderInventoryResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = AddOrderInventoryResponse200Item.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[list[AddOrderInventoryResponse200Item]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrderInventoryUpdate,

) -> Response[list[AddOrderInventoryResponse200Item]]:
    """ Add Inventory for Ordered Product

     Use this API to add inventory for ordered products that are out of stock or low on quantity. You
    have to pass the order id and order product id. You can also specify the number of items.

    **Notes:**
    - Inventory sync of your account must be turned on to use this API.
    - The order_id to be passed is the shiprocket order id.
    If you don't know the product id, Use the 'Get Product Details' API to get details about all the
    existing products.

    Args:
        body (OrderInventoryUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AddOrderInventoryResponse200Item]]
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
    body: OrderInventoryUpdate,

) -> list[AddOrderInventoryResponse200Item] | None:
    """ Add Inventory for Ordered Product

     Use this API to add inventory for ordered products that are out of stock or low on quantity. You
    have to pass the order id and order product id. You can also specify the number of items.

    **Notes:**
    - Inventory sync of your account must be turned on to use this API.
    - The order_id to be passed is the shiprocket order id.
    If you don't know the product id, Use the 'Get Product Details' API to get details about all the
    existing products.

    Args:
        body (OrderInventoryUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AddOrderInventoryResponse200Item]
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrderInventoryUpdate,

) -> Response[list[AddOrderInventoryResponse200Item]]:
    """ Add Inventory for Ordered Product

     Use this API to add inventory for ordered products that are out of stock or low on quantity. You
    have to pass the order id and order product id. You can also specify the number of items.

    **Notes:**
    - Inventory sync of your account must be turned on to use this API.
    - The order_id to be passed is the shiprocket order id.
    If you don't know the product id, Use the 'Get Product Details' API to get details about all the
    existing products.

    Args:
        body (OrderInventoryUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AddOrderInventoryResponse200Item]]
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
    body: OrderInventoryUpdate,

) -> list[AddOrderInventoryResponse200Item] | None:
    """ Add Inventory for Ordered Product

     Use this API to add inventory for ordered products that are out of stock or low on quantity. You
    have to pass the order id and order product id. You can also specify the number of items.

    **Notes:**
    - Inventory sync of your account must be turned on to use this API.
    - The order_id to be passed is the shiprocket order id.
    If you don't know the product id, Use the 'Get Product Details' API to get details about all the
    existing products.

    Args:
        body (OrderInventoryUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AddOrderInventoryResponse200Item]
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
