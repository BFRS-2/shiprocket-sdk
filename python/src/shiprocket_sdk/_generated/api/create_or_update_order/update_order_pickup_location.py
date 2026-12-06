from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_minimal import ErrorMinimal
from ...models.error_update_order_pickup_location_400 import ErrorUpdateOrderPickupLocation400
from ...models.update_order_pickup_location_body import UpdateOrderPickupLocationBody
from ...models.update_order_pickup_location_response_200 import UpdateOrderPickupLocationResponse200
from typing import cast



def _get_kwargs(
    *,
    body: UpdateOrderPickupLocationBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/orders/address/pickup",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateOrderPickupLocationResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorUpdateOrderPickupLocation400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateOrderPickupLocationBody,

) -> Response[Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200]:
    """ Change/Update Pickup Location of Created Orders

     **What it does:** Moves one or more existing orders to another pickup location already saved on your
    account.

    **When to use it:** Use it when orders carry the wrong pickup location; get the location names from
    [`listPickupLocations`](/api/v1/ops/listPickupLocations/).

    **Cost and side effects:** Changes existing orders. No wallet charge.

    **How to undo:** Send the request again with the previous pickup location.

    Using this API, you can modify the pickup location of an already created order. Multiple order ids
    can be passed to update their pickup location together.

    **Note:**
    - Pickup location can only be changed/updated to an already existing pickup location in your
    account.
    - The 'order_id' to be passed is the Shiprocket order_id received at the time of order creation.
    - Multiple order ids can be passed as an array, separated by commas. eg: ["141414,142424,143434"]

    Args:
        body (UpdateOrderPickupLocationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200]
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
    body: UpdateOrderPickupLocationBody,

) -> Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200 | None:
    """ Change/Update Pickup Location of Created Orders

     **What it does:** Moves one or more existing orders to another pickup location already saved on your
    account.

    **When to use it:** Use it when orders carry the wrong pickup location; get the location names from
    [`listPickupLocations`](/api/v1/ops/listPickupLocations/).

    **Cost and side effects:** Changes existing orders. No wallet charge.

    **How to undo:** Send the request again with the previous pickup location.

    Using this API, you can modify the pickup location of an already created order. Multiple order ids
    can be passed to update their pickup location together.

    **Note:**
    - Pickup location can only be changed/updated to an already existing pickup location in your
    account.
    - The 'order_id' to be passed is the Shiprocket order_id received at the time of order creation.
    - Multiple order ids can be passed as an array, separated by commas. eg: ["141414,142424,143434"]

    Args:
        body (UpdateOrderPickupLocationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateOrderPickupLocationBody,

) -> Response[Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200]:
    """ Change/Update Pickup Location of Created Orders

     **What it does:** Moves one or more existing orders to another pickup location already saved on your
    account.

    **When to use it:** Use it when orders carry the wrong pickup location; get the location names from
    [`listPickupLocations`](/api/v1/ops/listPickupLocations/).

    **Cost and side effects:** Changes existing orders. No wallet charge.

    **How to undo:** Send the request again with the previous pickup location.

    Using this API, you can modify the pickup location of an already created order. Multiple order ids
    can be passed to update their pickup location together.

    **Note:**
    - Pickup location can only be changed/updated to an already existing pickup location in your
    account.
    - The 'order_id' to be passed is the Shiprocket order_id received at the time of order creation.
    - Multiple order ids can be passed as an array, separated by commas. eg: ["141414,142424,143434"]

    Args:
        body (UpdateOrderPickupLocationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200]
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
    body: UpdateOrderPickupLocationBody,

) -> Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200 | None:
    """ Change/Update Pickup Location of Created Orders

     **What it does:** Moves one or more existing orders to another pickup location already saved on your
    account.

    **When to use it:** Use it when orders carry the wrong pickup location; get the location names from
    [`listPickupLocations`](/api/v1/ops/listPickupLocations/).

    **Cost and side effects:** Changes existing orders. No wallet charge.

    **How to undo:** Send the request again with the previous pickup location.

    Using this API, you can modify the pickup location of an already created order. Multiple order ids
    can be passed to update their pickup location together.

    **Note:**
    - Pickup location can only be changed/updated to an already existing pickup location in your
    account.
    - The 'order_id' to be passed is the Shiprocket order_id received at the time of order creation.
    - Multiple order ids can be passed as an array, separated by commas. eg: ["141414,142424,143434"]

    Args:
        body (UpdateOrderPickupLocationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | ErrorUpdateOrderPickupLocation400 | UpdateOrderPickupLocationResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
