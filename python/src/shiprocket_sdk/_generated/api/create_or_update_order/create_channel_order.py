from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_channel_order_body import CreateChannelOrderBody
from ...models.create_channel_order_response_200 import CreateChannelOrderResponse200
from ...models.error_create_channel_order_400 import ErrorCreateChannelOrder400
from ...models.error_create_channel_order_422 import ErrorCreateChannelOrder422
from typing import cast



def _get_kwargs(
    *,
    body: CreateChannelOrderBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/create",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422 | None:
    if response.status_code == 200:
        response_200 = CreateChannelOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorCreateChannelOrder400.from_dict(response.json())



        return response_400

    if response.status_code == 422:
        response_422 = ErrorCreateChannelOrder422.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateChannelOrderBody,

) -> Response[CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422]:
    """ Create Channel Specific Order

     This API can be used to create a custom order, the same as the Custom order API, except that you
    have to specify and select a custom channel to create the order.

    The order created will be added under the specified channel. All the other parameters are the same.

    **Note:**

    - Channel_id field is required.

    - Order_id cannot be the same as the already existing order id.

    - Inventory Sync must be turned on to use this API. This can be done under the 'Channels' portion on
    the left-hand panel of your Shiprocket account.

    - Inventory details of your Shiprocket account can be accessed using the 'Get Inventory Details'
    API.

    Args:
        body (CreateChannelOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422]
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
    body: CreateChannelOrderBody,

) -> CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422 | None:
    """ Create Channel Specific Order

     This API can be used to create a custom order, the same as the Custom order API, except that you
    have to specify and select a custom channel to create the order.

    The order created will be added under the specified channel. All the other parameters are the same.

    **Note:**

    - Channel_id field is required.

    - Order_id cannot be the same as the already existing order id.

    - Inventory Sync must be turned on to use this API. This can be done under the 'Channels' portion on
    the left-hand panel of your Shiprocket account.

    - Inventory details of your Shiprocket account can be accessed using the 'Get Inventory Details'
    API.

    Args:
        body (CreateChannelOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateChannelOrderBody,

) -> Response[CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422]:
    """ Create Channel Specific Order

     This API can be used to create a custom order, the same as the Custom order API, except that you
    have to specify and select a custom channel to create the order.

    The order created will be added under the specified channel. All the other parameters are the same.

    **Note:**

    - Channel_id field is required.

    - Order_id cannot be the same as the already existing order id.

    - Inventory Sync must be turned on to use this API. This can be done under the 'Channels' portion on
    the left-hand panel of your Shiprocket account.

    - Inventory details of your Shiprocket account can be accessed using the 'Get Inventory Details'
    API.

    Args:
        body (CreateChannelOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422]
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
    body: CreateChannelOrderBody,

) -> CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422 | None:
    """ Create Channel Specific Order

     This API can be used to create a custom order, the same as the Custom order API, except that you
    have to specify and select a custom channel to create the order.

    The order created will be added under the specified channel. All the other parameters are the same.

    **Note:**

    - Channel_id field is required.

    - Order_id cannot be the same as the already existing order id.

    - Inventory Sync must be turned on to use this API. This can be done under the 'Channels' portion on
    the left-hand panel of your Shiprocket account.

    - Inventory details of your Shiprocket account can be accessed using the 'Get Inventory Details'
    API.

    Args:
        body (CreateChannelOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateChannelOrderResponse200 | ErrorCreateChannelOrder400 | ErrorCreateChannelOrder422
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
