from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_update_inventory_400 import ErrorUpdateInventory400
from ...models.update_inventory_body import UpdateInventoryBody
from ...models.update_inventory_response_200 import UpdateInventoryResponse200
from typing import cast



def _get_kwargs(
    product_id: int,
    *,
    body: UpdateInventoryBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/inventory/{product_id}/update".format(product_id=quote(str(product_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorUpdateInventory400 | UpdateInventoryResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateInventoryResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorUpdateInventory400.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorUpdateInventory400 | UpdateInventoryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInventoryBody,

) -> Response[Error | ErrorUpdateInventory400 | UpdateInventoryResponse200]:
    """ Update Your Inventory

     **What it does:** Changes the inventory quantity of one product.

    **When to use it:** Use it to keep stock in step with your own system. Get the `product_id` from
    [`listInventory`](/api/v1/ops/listInventory/) first.

    **Cost and side effects:** Changes the product's inventory. No wallet charge.

    **How to undo:** Send the request again to set the previous quantity.

    This API is used to update your product inventory details.

    First, you need to pass the product_id of the product in the endpoint URL.
    You can then set the quantity and action you want to perform on the existing inventory of the
    specified product.

    **Note:**
    - The product_id can be found using the 'Get Inventory Details' API.
    - The id is to be passed in the endpoint URL itself.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/inventory/17454637/update	|

    Args:
        product_id (int):
        body (UpdateInventoryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorUpdateInventory400 | UpdateInventoryResponse200]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    product_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInventoryBody,

) -> Error | ErrorUpdateInventory400 | UpdateInventoryResponse200 | None:
    """ Update Your Inventory

     **What it does:** Changes the inventory quantity of one product.

    **When to use it:** Use it to keep stock in step with your own system. Get the `product_id` from
    [`listInventory`](/api/v1/ops/listInventory/) first.

    **Cost and side effects:** Changes the product's inventory. No wallet charge.

    **How to undo:** Send the request again to set the previous quantity.

    This API is used to update your product inventory details.

    First, you need to pass the product_id of the product in the endpoint URL.
    You can then set the quantity and action you want to perform on the existing inventory of the
    specified product.

    **Note:**
    - The product_id can be found using the 'Get Inventory Details' API.
    - The id is to be passed in the endpoint URL itself.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/inventory/17454637/update	|

    Args:
        product_id (int):
        body (UpdateInventoryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorUpdateInventory400 | UpdateInventoryResponse200
     """


    return sync_detailed(
        product_id=product_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    product_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInventoryBody,

) -> Response[Error | ErrorUpdateInventory400 | UpdateInventoryResponse200]:
    """ Update Your Inventory

     **What it does:** Changes the inventory quantity of one product.

    **When to use it:** Use it to keep stock in step with your own system. Get the `product_id` from
    [`listInventory`](/api/v1/ops/listInventory/) first.

    **Cost and side effects:** Changes the product's inventory. No wallet charge.

    **How to undo:** Send the request again to set the previous quantity.

    This API is used to update your product inventory details.

    First, you need to pass the product_id of the product in the endpoint URL.
    You can then set the quantity and action you want to perform on the existing inventory of the
    specified product.

    **Note:**
    - The product_id can be found using the 'Get Inventory Details' API.
    - The id is to be passed in the endpoint URL itself.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/inventory/17454637/update	|

    Args:
        product_id (int):
        body (UpdateInventoryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorUpdateInventory400 | UpdateInventoryResponse200]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    product_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateInventoryBody,

) -> Error | ErrorUpdateInventory400 | UpdateInventoryResponse200 | None:
    """ Update Your Inventory

     **What it does:** Changes the inventory quantity of one product.

    **When to use it:** Use it to keep stock in step with your own system. Get the `product_id` from
    [`listInventory`](/api/v1/ops/listInventory/) first.

    **Cost and side effects:** Changes the product's inventory. No wallet charge.

    **How to undo:** Send the request again to set the previous quantity.

    This API is used to update your product inventory details.

    First, you need to pass the product_id of the product in the endpoint URL.
    You can then set the quantity and action you want to perform on the existing inventory of the
    specified product.

    **Note:**
    - The product_id can be found using the 'Get Inventory Details' API.
    - The id is to be passed in the endpoint URL itself.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/inventory/17454637/update	|

    Args:
        product_id (int):
        body (UpdateInventoryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorUpdateInventory400 | UpdateInventoryResponse200
     """


    return (await asyncio_detailed(
        product_id=product_id,
client=client,
body=body,

    )).parsed
