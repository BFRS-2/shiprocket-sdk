from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_custom_channel_body import CreateCustomChannelBody
from ...models.create_custom_channel_response_200 import CreateCustomChannelResponse200
from ...models.error import Error
from ...models.error_validation import ErrorValidation
from typing import cast



def _get_kwargs(
    *,
    body: CreateCustomChannelBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/channels",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateCustomChannelResponse200 | Error | ErrorValidation | None:
    if response.status_code == 200:
        response_200 = CreateCustomChannelResponse200.from_dict(response.json())



        return response_200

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateCustomChannelResponse200 | Error | ErrorValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCustomChannelBody,

) -> Response[CreateCustomChannelResponse200 | Error | ErrorValidation]:
    """ Create a custom channel

     **What it does:** Creates a custom channel on your account and returns its id.

    **When to use it:** Use it when orders need a channel of their own. Names must be unique, so check
    [`listChannels`](/api/v1/ops/listChannels/) first.

    **Cost and side effects:** Creates a channel, counted against the channel limit of your plan. No
    wallet charge. What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Creates a custom channel on your account and returns its id. The channel is always a custom (manual)
    channel: order, inventory and catalogue sync stay off, and you push orders to it yourself. `name`
    must be unique on your account and at most 12 characters. Send `order_status_mapper` as `true` to
    have order-status updates pushed to the channel, and `payment_status_mapper` as `true` for payment-
    status updates. Channel creation over the API is off by default — until it is enabled for your
    account every request answers 403 with a message pointing at your account manager or Tech Support. A
    name that is already taken, or a request that would take you past the channel limit of your plan, is
    refused before the channel is created.

    Args:
        body (CreateCustomChannelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCustomChannelResponse200 | Error | ErrorValidation]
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
    body: CreateCustomChannelBody,

) -> CreateCustomChannelResponse200 | Error | ErrorValidation | None:
    """ Create a custom channel

     **What it does:** Creates a custom channel on your account and returns its id.

    **When to use it:** Use it when orders need a channel of their own. Names must be unique, so check
    [`listChannels`](/api/v1/ops/listChannels/) first.

    **Cost and side effects:** Creates a channel, counted against the channel limit of your plan. No
    wallet charge. What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Creates a custom channel on your account and returns its id. The channel is always a custom (manual)
    channel: order, inventory and catalogue sync stay off, and you push orders to it yourself. `name`
    must be unique on your account and at most 12 characters. Send `order_status_mapper` as `true` to
    have order-status updates pushed to the channel, and `payment_status_mapper` as `true` for payment-
    status updates. Channel creation over the API is off by default — until it is enabled for your
    account every request answers 403 with a message pointing at your account manager or Tech Support. A
    name that is already taken, or a request that would take you past the channel limit of your plan, is
    refused before the channel is created.

    Args:
        body (CreateCustomChannelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCustomChannelResponse200 | Error | ErrorValidation
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCustomChannelBody,

) -> Response[CreateCustomChannelResponse200 | Error | ErrorValidation]:
    """ Create a custom channel

     **What it does:** Creates a custom channel on your account and returns its id.

    **When to use it:** Use it when orders need a channel of their own. Names must be unique, so check
    [`listChannels`](/api/v1/ops/listChannels/) first.

    **Cost and side effects:** Creates a channel, counted against the channel limit of your plan. No
    wallet charge. What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Creates a custom channel on your account and returns its id. The channel is always a custom (manual)
    channel: order, inventory and catalogue sync stay off, and you push orders to it yourself. `name`
    must be unique on your account and at most 12 characters. Send `order_status_mapper` as `true` to
    have order-status updates pushed to the channel, and `payment_status_mapper` as `true` for payment-
    status updates. Channel creation over the API is off by default — until it is enabled for your
    account every request answers 403 with a message pointing at your account manager or Tech Support. A
    name that is already taken, or a request that would take you past the channel limit of your plan, is
    refused before the channel is created.

    Args:
        body (CreateCustomChannelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCustomChannelResponse200 | Error | ErrorValidation]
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
    body: CreateCustomChannelBody,

) -> CreateCustomChannelResponse200 | Error | ErrorValidation | None:
    """ Create a custom channel

     **What it does:** Creates a custom channel on your account and returns its id.

    **When to use it:** Use it when orders need a channel of their own. Names must be unique, so check
    [`listChannels`](/api/v1/ops/listChannels/) first.

    **Cost and side effects:** Creates a channel, counted against the channel limit of your plan. No
    wallet charge. What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Creates a custom channel on your account and returns its id. The channel is always a custom (manual)
    channel: order, inventory and catalogue sync stay off, and you push orders to it yourself. `name`
    must be unique on your account and at most 12 characters. Send `order_status_mapper` as `true` to
    have order-status updates pushed to the channel, and `payment_status_mapper` as `true` for payment-
    status updates. Channel creation over the API is off by default — until it is enabled for your
    account every request answers 403 with a message pointing at your account manager or Tech Support. A
    name that is already taken, or a request that would take you past the channel limit of your plan, is
    refused before the channel is created.

    Args:
        body (CreateCustomChannelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCustomChannelResponse200 | Error | ErrorValidation
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
