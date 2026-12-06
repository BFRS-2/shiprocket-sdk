from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_pickup_location_body import AddPickupLocationBody
from ...models.add_pickup_location_response_200 import AddPickupLocationResponse200
from ...models.error import Error
from ...models.error_add_pickup_location_422 import ErrorAddPickupLocation422
from typing import cast



def _get_kwargs(
    *,
    body: AddPickupLocationBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/settings/company/addpickup",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422 | None:
    if response.status_code == 200:
        response_200 = AddPickupLocationResponse200.from_dict(response.json())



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
        response_422 = ErrorAddPickupLocation422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddPickupLocationBody,

) -> Response[AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422]:
    """ Add a New Pickup Location

     **What it does:** Adds a pickup location to your account.

    **When to use it:** Use it when you ship from a new address. Check
    [`listPickupLocations`](/api/v1/ops/listPickupLocations/) first so you do not add it twice.

    **Cost and side effects:** Creates a pickup location. No wallet charge. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API can be used to add a new pickup location to your account.
    Pass the minimum required parameters to add the location.
    Further details to the address can be added if required.

    Args:
        body (AddPickupLocationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422]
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
    body: AddPickupLocationBody,

) -> AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422 | None:
    """ Add a New Pickup Location

     **What it does:** Adds a pickup location to your account.

    **When to use it:** Use it when you ship from a new address. Check
    [`listPickupLocations`](/api/v1/ops/listPickupLocations/) first so you do not add it twice.

    **Cost and side effects:** Creates a pickup location. No wallet charge. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API can be used to add a new pickup location to your account.
    Pass the minimum required parameters to add the location.
    Further details to the address can be added if required.

    Args:
        body (AddPickupLocationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddPickupLocationBody,

) -> Response[AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422]:
    """ Add a New Pickup Location

     **What it does:** Adds a pickup location to your account.

    **When to use it:** Use it when you ship from a new address. Check
    [`listPickupLocations`](/api/v1/ops/listPickupLocations/) first so you do not add it twice.

    **Cost and side effects:** Creates a pickup location. No wallet charge. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API can be used to add a new pickup location to your account.
    Pass the minimum required parameters to add the location.
    Further details to the address can be added if required.

    Args:
        body (AddPickupLocationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422]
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
    body: AddPickupLocationBody,

) -> AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422 | None:
    """ Add a New Pickup Location

     **What it does:** Adds a pickup location to your account.

    **When to use it:** Use it when you ship from a new address. Check
    [`listPickupLocations`](/api/v1/ops/listPickupLocations/) first so you do not add it twice.

    **Cost and side effects:** Creates a pickup location. No wallet charge. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API can be used to add a new pickup location to your account.
    Pass the minimum required parameters to add the location.
    Further details to the address can be added if required.

    Args:
        body (AddPickupLocationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddPickupLocationResponse200 | Error | ErrorAddPickupLocation422
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
