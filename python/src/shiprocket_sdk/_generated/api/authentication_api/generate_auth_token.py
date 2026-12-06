from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_generate_auth_token_422 import ErrorGenerateAuthToken422
from ...models.generate_auth_token_body import GenerateAuthTokenBody
from ...models.generate_auth_token_response_200 import GenerateAuthTokenResponse200
from typing import cast



def _get_kwargs(
    *,
    body: GenerateAuthTokenBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/auth/login",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200 | None:
    if response.status_code == 200:
        response_200 = GenerateAuthTokenResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 422:
        response_422 = ErrorGenerateAuthToken422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateAuthTokenBody,

) -> Response[Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200]:
    """ Generate Token

     **What it does:** Signs in an API user and returns the bearer token every other request needs.

    **When to use it:** Call it at the start of a session and again when a request answers `401`; reuse
    the token in between.

    **Cost and side effects:** No wallet charge. It creates no order, shipment or courier booking.

    **How to undo:** Nothing to undo. To invalidate the token, call
    [`revokeAuthToken`](/api/v1/ops/revokeAuthToken/).

    Exchange the email and password of a Shiprocket **API user** for a JSON Web Token. Send the token on
    every other request as `Authorization: Bearer <token>`; it is the token the try-it panel on this
    portal uses after you sign in. Cache the token and refresh it when the API answers 401 rather than
    signing in on every request. Use an API user, created under **Settings › API › Configure** in your
    Shiprocket account.

    Args:
        body (GenerateAuthTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200]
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
    body: GenerateAuthTokenBody,

) -> Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200 | None:
    """ Generate Token

     **What it does:** Signs in an API user and returns the bearer token every other request needs.

    **When to use it:** Call it at the start of a session and again when a request answers `401`; reuse
    the token in between.

    **Cost and side effects:** No wallet charge. It creates no order, shipment or courier booking.

    **How to undo:** Nothing to undo. To invalidate the token, call
    [`revokeAuthToken`](/api/v1/ops/revokeAuthToken/).

    Exchange the email and password of a Shiprocket **API user** for a JSON Web Token. Send the token on
    every other request as `Authorization: Bearer <token>`; it is the token the try-it panel on this
    portal uses after you sign in. Cache the token and refresh it when the API answers 401 rather than
    signing in on every request. Use an API user, created under **Settings › API › Configure** in your
    Shiprocket account.

    Args:
        body (GenerateAuthTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateAuthTokenBody,

) -> Response[Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200]:
    """ Generate Token

     **What it does:** Signs in an API user and returns the bearer token every other request needs.

    **When to use it:** Call it at the start of a session and again when a request answers `401`; reuse
    the token in between.

    **Cost and side effects:** No wallet charge. It creates no order, shipment or courier booking.

    **How to undo:** Nothing to undo. To invalidate the token, call
    [`revokeAuthToken`](/api/v1/ops/revokeAuthToken/).

    Exchange the email and password of a Shiprocket **API user** for a JSON Web Token. Send the token on
    every other request as `Authorization: Bearer <token>`; it is the token the try-it panel on this
    portal uses after you sign in. Cache the token and refresh it when the API answers 401 rather than
    signing in on every request. Use an API user, created under **Settings › API › Configure** in your
    Shiprocket account.

    Args:
        body (GenerateAuthTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200]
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
    body: GenerateAuthTokenBody,

) -> Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200 | None:
    """ Generate Token

     **What it does:** Signs in an API user and returns the bearer token every other request needs.

    **When to use it:** Call it at the start of a session and again when a request answers `401`; reuse
    the token in between.

    **Cost and side effects:** No wallet charge. It creates no order, shipment or courier booking.

    **How to undo:** Nothing to undo. To invalidate the token, call
    [`revokeAuthToken`](/api/v1/ops/revokeAuthToken/).

    Exchange the email and password of a Shiprocket **API user** for a JSON Web Token. Send the token on
    every other request as `Authorization: Bearer <token>`; it is the token the try-it panel on this
    portal uses after you sign in. Cache the token and refresh it when the API answers 401 rather than
    signing in on every request. Use an API user, created under **Settings › API › Configure** in your
    Shiprocket account.

    Args:
        body (GenerateAuthTokenBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorGenerateAuthToken422 | GenerateAuthTokenResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
