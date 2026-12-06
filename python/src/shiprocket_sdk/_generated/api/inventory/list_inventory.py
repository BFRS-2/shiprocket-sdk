from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_inventory_response_200 import ListInventoryResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'updated_at',
    sku_filter: str | Unset = UNSET,
    color_filter: str | Unset = UNSET,
    brand_filter: str | Unset = UNSET,
    product_name_filter: str | Unset = UNSET,
    category_name_filter: str | Unset = UNSET,
    available_quantity_filter: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["per_page"] = per_page

    params["sort"] = sort

    params["sort_by"] = sort_by

    params["sku_filter"] = sku_filter

    params["color_filter"] = color_filter

    params["brand_filter"] = brand_filter

    params["product_name_filter"] = product_name_filter

    params["category_name_filter"] = category_name_filter

    params["available_quantity_filter"] = available_quantity_filter


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/inventory",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListInventoryResponse200 | None:
    if response.status_code == 200:
        response_200 = ListInventoryResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListInventoryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'updated_at',
    sku_filter: str | Unset = UNSET,
    color_filter: str | Unset = UNSET,
    brand_filter: str | Unset = UNSET,
    product_name_filter: str | Unset = UNSET,
    category_name_filter: str | Unset = UNSET,
    available_quantity_filter: int | Unset = UNSET,

) -> Response[Error | ListInventoryResponse200]:
    """ Get Inventory Details

     This API can be used to check the inventory details of a product sku.
    There are no required parameters for this API, but additional parameters can be used to sort and
    filter the data.

    In case no filter conditions are passed, the details are displayed in the default JSON format.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort (str | Unset):  Default: 'DESC'.
        sort_by (str | Unset):  Default: 'updated_at'.
        sku_filter (str | Unset):
        color_filter (str | Unset):
        brand_filter (str | Unset):
        product_name_filter (str | Unset):
        category_name_filter (str | Unset):
        available_quantity_filter (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListInventoryResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,
sku_filter=sku_filter,
color_filter=color_filter,
brand_filter=brand_filter,
product_name_filter=product_name_filter,
category_name_filter=category_name_filter,
available_quantity_filter=available_quantity_filter,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'updated_at',
    sku_filter: str | Unset = UNSET,
    color_filter: str | Unset = UNSET,
    brand_filter: str | Unset = UNSET,
    product_name_filter: str | Unset = UNSET,
    category_name_filter: str | Unset = UNSET,
    available_quantity_filter: int | Unset = UNSET,

) -> Error | ListInventoryResponse200 | None:
    """ Get Inventory Details

     This API can be used to check the inventory details of a product sku.
    There are no required parameters for this API, but additional parameters can be used to sort and
    filter the data.

    In case no filter conditions are passed, the details are displayed in the default JSON format.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort (str | Unset):  Default: 'DESC'.
        sort_by (str | Unset):  Default: 'updated_at'.
        sku_filter (str | Unset):
        color_filter (str | Unset):
        brand_filter (str | Unset):
        product_name_filter (str | Unset):
        category_name_filter (str | Unset):
        available_quantity_filter (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListInventoryResponse200
     """


    return sync_detailed(
        client=client,
page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,
sku_filter=sku_filter,
color_filter=color_filter,
brand_filter=brand_filter,
product_name_filter=product_name_filter,
category_name_filter=category_name_filter,
available_quantity_filter=available_quantity_filter,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'updated_at',
    sku_filter: str | Unset = UNSET,
    color_filter: str | Unset = UNSET,
    brand_filter: str | Unset = UNSET,
    product_name_filter: str | Unset = UNSET,
    category_name_filter: str | Unset = UNSET,
    available_quantity_filter: int | Unset = UNSET,

) -> Response[Error | ListInventoryResponse200]:
    """ Get Inventory Details

     This API can be used to check the inventory details of a product sku.
    There are no required parameters for this API, but additional parameters can be used to sort and
    filter the data.

    In case no filter conditions are passed, the details are displayed in the default JSON format.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort (str | Unset):  Default: 'DESC'.
        sort_by (str | Unset):  Default: 'updated_at'.
        sku_filter (str | Unset):
        color_filter (str | Unset):
        brand_filter (str | Unset):
        product_name_filter (str | Unset):
        category_name_filter (str | Unset):
        available_quantity_filter (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListInventoryResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,
sku_filter=sku_filter,
color_filter=color_filter,
brand_filter=brand_filter,
product_name_filter=product_name_filter,
category_name_filter=category_name_filter,
available_quantity_filter=available_quantity_filter,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'updated_at',
    sku_filter: str | Unset = UNSET,
    color_filter: str | Unset = UNSET,
    brand_filter: str | Unset = UNSET,
    product_name_filter: str | Unset = UNSET,
    category_name_filter: str | Unset = UNSET,
    available_quantity_filter: int | Unset = UNSET,

) -> Error | ListInventoryResponse200 | None:
    """ Get Inventory Details

     This API can be used to check the inventory details of a product sku.
    There are no required parameters for this API, but additional parameters can be used to sort and
    filter the data.

    In case no filter conditions are passed, the details are displayed in the default JSON format.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort (str | Unset):  Default: 'DESC'.
        sort_by (str | Unset):  Default: 'updated_at'.
        sku_filter (str | Unset):
        color_filter (str | Unset):
        brand_filter (str | Unset):
        product_name_filter (str | Unset):
        category_name_filter (str | Unset):
        available_quantity_filter (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListInventoryResponse200
     """


    return (await asyncio_detailed(
        client=client,
page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,
sku_filter=sku_filter,
color_filter=color_filter,
brand_filter=brand_filter,
product_name_filter=product_name_filter,
category_name_filter=category_name_filter,
available_quantity_filter=available_quantity_filter,

    )).parsed
