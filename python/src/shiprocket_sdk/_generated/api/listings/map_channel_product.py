from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_map_channel_product_400 import ErrorMapChannelProduct400
from ...models.map_channel_product_body import MapChannelProductBody
from ...models.map_channel_product_response_200 import MapChannelProductResponse200
from typing import cast



def _get_kwargs(
    *,
    body: MapChannelProductBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/listings/link",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200 | None:
    if response.status_code == 200:
        response_200 = MapChannelProductResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = ErrorMapChannelProduct400.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MapChannelProductBody,

) -> Response[Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200]:
    """ Map Channel Product

     **What it does:** Maps a product in a channel catalogue to a product in your master catalogue.

    **When to use it:** Use it with a listing id from
    [`listChannelListings`](/api/v1/ops/listChannelListings/) and a product id from
    [`listProducts`](/api/v1/ops/listProducts/).

    **Cost and side effects:** Changes the catalogue mapping. No wallet charge. What a repeat of the
    same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to map a product present in the channel catalogue to a product present in the master
    catalogue.

    Pass the product and listing id for the successful call of the API

    Args:
        body (MapChannelProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200]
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
    body: MapChannelProductBody,

) -> Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200 | None:
    """ Map Channel Product

     **What it does:** Maps a product in a channel catalogue to a product in your master catalogue.

    **When to use it:** Use it with a listing id from
    [`listChannelListings`](/api/v1/ops/listChannelListings/) and a product id from
    [`listProducts`](/api/v1/ops/listProducts/).

    **Cost and side effects:** Changes the catalogue mapping. No wallet charge. What a repeat of the
    same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to map a product present in the channel catalogue to a product present in the master
    catalogue.

    Pass the product and listing id for the successful call of the API

    Args:
        body (MapChannelProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MapChannelProductBody,

) -> Response[Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200]:
    """ Map Channel Product

     **What it does:** Maps a product in a channel catalogue to a product in your master catalogue.

    **When to use it:** Use it with a listing id from
    [`listChannelListings`](/api/v1/ops/listChannelListings/) and a product id from
    [`listProducts`](/api/v1/ops/listProducts/).

    **Cost and side effects:** Changes the catalogue mapping. No wallet charge. What a repeat of the
    same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to map a product present in the channel catalogue to a product present in the master
    catalogue.

    Pass the product and listing id for the successful call of the API

    Args:
        body (MapChannelProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200]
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
    body: MapChannelProductBody,

) -> Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200 | None:
    """ Map Channel Product

     **What it does:** Maps a product in a channel catalogue to a product in your master catalogue.

    **When to use it:** Use it with a listing id from
    [`listChannelListings`](/api/v1/ops/listChannelListings/) and a product id from
    [`listProducts`](/api/v1/ops/listProducts/).

    **Cost and side effects:** Changes the catalogue mapping. No wallet charge. What a repeat of the
    same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to map a product present in the channel catalogue to a product present in the master
    catalogue.

    Pass the product and listing id for the successful call of the API

    Args:
        body (MapChannelProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorMapChannelProduct400 | MapChannelProductResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
