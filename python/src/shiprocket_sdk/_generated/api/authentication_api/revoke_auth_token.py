from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/auth/logout",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | str | None:
    if response.status_code == 202:
        response_202 = response.text
        return response_202

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | str]:
    """ Token Logout

     **What it does:** Invalidates the API token sent with the request.

    **When to use it:** Call it when you retire an integration or rotate credentials.

    **Cost and side effects:** No wallet charge. Requests that use the same token are rejected
    afterwards.

    **How to undo:** Sign in again with [`generateAuthToken`](/api/v1/ops/generateAuthToken/) to get a
    new token.

    Invalidates the current API token. Call it when an integration is decommissioned or when you rotate
    credentials; subsequent requests with the same token are rejected until you sign in again with `POST
    /auth/login`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,

) -> Error | str | None:
    """ Token Logout

     **What it does:** Invalidates the API token sent with the request.

    **When to use it:** Call it when you retire an integration or rotate credentials.

    **Cost and side effects:** No wallet charge. Requests that use the same token are rejected
    afterwards.

    **How to undo:** Sign in again with [`generateAuthToken`](/api/v1/ops/generateAuthToken/) to get a
    new token.

    Invalidates the current API token. Call it when an integration is decommissioned or when you rotate
    credentials; subsequent requests with the same token are rejected until you sign in again with `POST
    /auth/login`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | str]:
    """ Token Logout

     **What it does:** Invalidates the API token sent with the request.

    **When to use it:** Call it when you retire an integration or rotate credentials.

    **Cost and side effects:** No wallet charge. Requests that use the same token are rejected
    afterwards.

    **How to undo:** Sign in again with [`generateAuthToken`](/api/v1/ops/generateAuthToken/) to get a
    new token.

    Invalidates the current API token. Call it when an integration is decommissioned or when you rotate
    credentials; subsequent requests with the same token are rejected until you sign in again with `POST
    /auth/login`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,

) -> Error | str | None:
    """ Token Logout

     **What it does:** Invalidates the API token sent with the request.

    **When to use it:** Call it when you retire an integration or rotate credentials.

    **Cost and side effects:** No wallet charge. Requests that use the same token are rejected
    afterwards.

    **How to undo:** Sign in again with [`generateAuthToken`](/api/v1/ops/generateAuthToken/) to get a
    new token.

    Invalidates the current API token. Call it when an integration is decommissioned or when you rotate
    credentials; subsequent requests with the same token are rejected until you sign in again with `POST
    /auth/login`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
