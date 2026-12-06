from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_pickup_locations_response_200 import ListPickupLocationsResponse200
from ...models.list_pickup_locations_response_429 import ListPickupLocationsResponse429
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    id: int | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    search: str | Unset = UNSET,
    is_active: str | Unset = UNSET,
    phone_verified: str | Unset = UNSET,
    is_order_creation: bool | Unset = UNSET,
    recent_addresses: bool | Unset = UNSET,
    return_order_creation: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["id"] = id

    params["page"] = page

    params["per_page"] = per_page

    params["search"] = search

    params["isActive"] = is_active

    params["phone_verified"] = phone_verified

    params["is_order_creation"] = is_order_creation

    params["recent_addresses"] = recent_addresses

    params["return_order_creation"] = return_order_creation


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/settings/company/pickup",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429 | None:
    if response.status_code == 200:
        response_200 = ListPickupLocationsResponse200.from_dict(response.json())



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
        response_429 = ListPickupLocationsResponse429.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    id: int | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    search: str | Unset = UNSET,
    is_active: str | Unset = UNSET,
    phone_verified: str | Unset = UNSET,
    is_order_creation: bool | Unset = UNSET,
    recent_addresses: bool | Unset = UNSET,
    return_order_creation: bool | Unset = UNSET,

) -> Response[Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429]:
    """ Get All Pickup  Locations

     Get a list of all pickup locations that have been added to your Shiprocket account through this API.

    No parameters are required, but without `page` every pickup address on the account is returned in
    one response, which can be thousands of rows. Send `page` and `per_page` to page through them; the
    response then carries `meta.pagination`.

    Args:
        id (int | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        search (str | Unset):
        is_active (str | Unset):
        phone_verified (str | Unset):
        is_order_creation (bool | Unset):
        recent_addresses (bool | Unset):
        return_order_creation (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429]
     """


    kwargs = _get_kwargs(
        id=id,
page=page,
per_page=per_page,
search=search,
is_active=is_active,
phone_verified=phone_verified,
is_order_creation=is_order_creation,
recent_addresses=recent_addresses,
return_order_creation=return_order_creation,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    id: int | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    search: str | Unset = UNSET,
    is_active: str | Unset = UNSET,
    phone_verified: str | Unset = UNSET,
    is_order_creation: bool | Unset = UNSET,
    recent_addresses: bool | Unset = UNSET,
    return_order_creation: bool | Unset = UNSET,

) -> Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429 | None:
    """ Get All Pickup  Locations

     Get a list of all pickup locations that have been added to your Shiprocket account through this API.

    No parameters are required, but without `page` every pickup address on the account is returned in
    one response, which can be thousands of rows. Send `page` and `per_page` to page through them; the
    response then carries `meta.pagination`.

    Args:
        id (int | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        search (str | Unset):
        is_active (str | Unset):
        phone_verified (str | Unset):
        is_order_creation (bool | Unset):
        recent_addresses (bool | Unset):
        return_order_creation (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429
     """


    return sync_detailed(
        client=client,
id=id,
page=page,
per_page=per_page,
search=search,
is_active=is_active,
phone_verified=phone_verified,
is_order_creation=is_order_creation,
recent_addresses=recent_addresses,
return_order_creation=return_order_creation,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    id: int | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    search: str | Unset = UNSET,
    is_active: str | Unset = UNSET,
    phone_verified: str | Unset = UNSET,
    is_order_creation: bool | Unset = UNSET,
    recent_addresses: bool | Unset = UNSET,
    return_order_creation: bool | Unset = UNSET,

) -> Response[Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429]:
    """ Get All Pickup  Locations

     Get a list of all pickup locations that have been added to your Shiprocket account through this API.

    No parameters are required, but without `page` every pickup address on the account is returned in
    one response, which can be thousands of rows. Send `page` and `per_page` to page through them; the
    response then carries `meta.pagination`.

    Args:
        id (int | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        search (str | Unset):
        is_active (str | Unset):
        phone_verified (str | Unset):
        is_order_creation (bool | Unset):
        recent_addresses (bool | Unset):
        return_order_creation (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429]
     """


    kwargs = _get_kwargs(
        id=id,
page=page,
per_page=per_page,
search=search,
is_active=is_active,
phone_verified=phone_verified,
is_order_creation=is_order_creation,
recent_addresses=recent_addresses,
return_order_creation=return_order_creation,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    id: int | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    search: str | Unset = UNSET,
    is_active: str | Unset = UNSET,
    phone_verified: str | Unset = UNSET,
    is_order_creation: bool | Unset = UNSET,
    recent_addresses: bool | Unset = UNSET,
    return_order_creation: bool | Unset = UNSET,

) -> Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429 | None:
    """ Get All Pickup  Locations

     Get a list of all pickup locations that have been added to your Shiprocket account through this API.

    No parameters are required, but without `page` every pickup address on the account is returned in
    one response, which can be thousands of rows. Send `page` and `per_page` to page through them; the
    response then carries `meta.pagination`.

    Args:
        id (int | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        search (str | Unset):
        is_active (str | Unset):
        phone_verified (str | Unset):
        is_order_creation (bool | Unset):
        recent_addresses (bool | Unset):
        return_order_creation (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPickupLocationsResponse200 | ListPickupLocationsResponse429
     """


    return (await asyncio_detailed(
        client=client,
id=id,
page=page,
per_page=per_page,
search=search,
is_active=is_active,
phone_verified=phone_verified,
is_order_creation=is_order_creation,
recent_addresses=recent_addresses,
return_order_creation=return_order_creation,

    )).parsed
