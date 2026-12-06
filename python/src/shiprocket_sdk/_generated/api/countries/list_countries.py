from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_countries_response_200 import ListCountriesResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/countries",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListCountriesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListCountriesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListCountriesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ListCountriesResponse200]:
    """ Get Country Codes

     This API lists all the countries present in the Shiprocket database and the respective country ids,
    ISO 2 and ISO 3 codes.

    There are a total of 44 available countries in the database. You can use these codes to check the
    serviceability and use them in your dropdown menu.

    No parameters are required to access this API.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCountriesResponse200]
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

) -> Error | ListCountriesResponse200 | None:
    """ Get Country Codes

     This API lists all the countries present in the Shiprocket database and the respective country ids,
    ISO 2 and ISO 3 codes.

    There are a total of 44 available countries in the database. You can use these codes to check the
    serviceability and use them in your dropdown menu.

    No parameters are required to access this API.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCountriesResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ListCountriesResponse200]:
    """ Get Country Codes

     This API lists all the countries present in the Shiprocket database and the respective country ids,
    ISO 2 and ISO 3 codes.

    There are a total of 44 available countries in the database. You can use these codes to check the
    serviceability and use them in your dropdown menu.

    No parameters are required to access this API.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCountriesResponse200]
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

) -> Error | ListCountriesResponse200 | None:
    """ Get Country Codes

     This API lists all the countries present in the Shiprocket database and the respective country ids,
    ISO 2 and ISO 3 codes.

    There are a total of 44 available countries in the database. You can use these codes to check the
    serviceability and use them in your dropdown menu.

    No parameters are required to access this API.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCountriesResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
