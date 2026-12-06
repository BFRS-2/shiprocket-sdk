from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_channels_response_200 import ListChannelsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    inactive_ch: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["inactive_ch"] = inactive_ch

    params["name_filter"] = name_filter

    params["channel_filter"] = channel_filter


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/channels",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListChannelsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListChannelsResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListChannelsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    inactive_ch: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,

) -> Response[Error | ListChannelsResponse200]:
    """ Get Integrated Channel Details

     This API shows a list of all the channels that have already been integrated with your Shiprocket
    account.

    No parameters are required to access this API.

    Args:
        inactive_ch (str | Unset):
        name_filter (str | Unset):
        channel_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListChannelsResponse200]
     """


    kwargs = _get_kwargs(
        inactive_ch=inactive_ch,
name_filter=name_filter,
channel_filter=channel_filter,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    inactive_ch: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,

) -> Error | ListChannelsResponse200 | None:
    """ Get Integrated Channel Details

     This API shows a list of all the channels that have already been integrated with your Shiprocket
    account.

    No parameters are required to access this API.

    Args:
        inactive_ch (str | Unset):
        name_filter (str | Unset):
        channel_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListChannelsResponse200
     """


    return sync_detailed(
        client=client,
inactive_ch=inactive_ch,
name_filter=name_filter,
channel_filter=channel_filter,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    inactive_ch: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,

) -> Response[Error | ListChannelsResponse200]:
    """ Get Integrated Channel Details

     This API shows a list of all the channels that have already been integrated with your Shiprocket
    account.

    No parameters are required to access this API.

    Args:
        inactive_ch (str | Unset):
        name_filter (str | Unset):
        channel_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListChannelsResponse200]
     """


    kwargs = _get_kwargs(
        inactive_ch=inactive_ch,
name_filter=name_filter,
channel_filter=channel_filter,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    inactive_ch: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,

) -> Error | ListChannelsResponse200 | None:
    """ Get Integrated Channel Details

     This API shows a list of all the channels that have already been integrated with your Shiprocket
    account.

    No parameters are required to access this API.

    Args:
        inactive_ch (str | Unset):
        name_filter (str | Unset):
        channel_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListChannelsResponse200
     """


    return (await asyncio_detailed(
        client=client,
inactive_ch=inactive_ch,
name_filter=name_filter,
channel_filter=channel_filter,

    )).parsed
