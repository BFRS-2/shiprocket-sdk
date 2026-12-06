from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_return_shipment_body import CreateReturnShipmentBody
from ...models.create_return_shipment_response_200 import CreateReturnShipmentResponse200
from ...models.error import Error
from ...models.error_validation import ErrorValidation
from typing import cast



def _get_kwargs(
    *,
    body: CreateReturnShipmentBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shipments/create/return-shipment",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateReturnShipmentResponse200 | Error | ErrorValidation | None:
    if response.status_code == 200:
        response_200 = CreateReturnShipmentResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 422:
        response_422 = ErrorValidation.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateReturnShipmentResponse200 | Error | ErrorValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateReturnShipmentBody,

) -> Response[CreateReturnShipmentResponse200 | Error | ErrorValidation]:
    """ Return

     Use this API to perform multiple tasks like Create, AWB generation & scheduling reverse pickups for
    your Returns.
    The specifications are the same as the custom return order API, with a few exceptions.

    **Notes:**

    - pickup_location field is not required.

    - Label and Manifest are not required in case of returns.

    Args:
        body (CreateReturnShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateReturnShipmentResponse200 | Error | ErrorValidation]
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
    body: CreateReturnShipmentBody,

) -> CreateReturnShipmentResponse200 | Error | ErrorValidation | None:
    """ Return

     Use this API to perform multiple tasks like Create, AWB generation & scheduling reverse pickups for
    your Returns.
    The specifications are the same as the custom return order API, with a few exceptions.

    **Notes:**

    - pickup_location field is not required.

    - Label and Manifest are not required in case of returns.

    Args:
        body (CreateReturnShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateReturnShipmentResponse200 | Error | ErrorValidation
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateReturnShipmentBody,

) -> Response[CreateReturnShipmentResponse200 | Error | ErrorValidation]:
    """ Return

     Use this API to perform multiple tasks like Create, AWB generation & scheduling reverse pickups for
    your Returns.
    The specifications are the same as the custom return order API, with a few exceptions.

    **Notes:**

    - pickup_location field is not required.

    - Label and Manifest are not required in case of returns.

    Args:
        body (CreateReturnShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateReturnShipmentResponse200 | Error | ErrorValidation]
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
    body: CreateReturnShipmentBody,

) -> CreateReturnShipmentResponse200 | Error | ErrorValidation | None:
    """ Return

     Use this API to perform multiple tasks like Create, AWB generation & scheduling reverse pickups for
    your Returns.
    The specifications are the same as the custom return order API, with a few exceptions.

    **Notes:**

    - pickup_location field is not required.

    - Label and Manifest are not required in case of returns.

    Args:
        body (CreateReturnShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateReturnShipmentResponse200 | Error | ErrorValidation
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
