from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_country_zones_response_200 import ListCountryZonesResponse200
from typing import cast



def _get_kwargs(
    country_id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/countries/show/{country_id}".format(country_id=quote(str(country_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListCountryZonesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListCountryZonesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListCountryZonesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    country_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ListCountryZonesResponse200]:
    """ Get All Zones

     Use this API to get a further list of all the available zones within a country, along with their ids
    and details.

    The country ID must be passed as a path parameter to access this API.
    No other body parameters are required.

    #### Path:


    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/countries/show/4 	|

    Args:
        country_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCountryZonesResponse200]
     """


    kwargs = _get_kwargs(
        country_id=country_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    country_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | ListCountryZonesResponse200 | None:
    """ Get All Zones

     Use this API to get a further list of all the available zones within a country, along with their ids
    and details.

    The country ID must be passed as a path parameter to access this API.
    No other body parameters are required.

    #### Path:


    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/countries/show/4 	|

    Args:
        country_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCountryZonesResponse200
     """


    return sync_detailed(
        country_id=country_id,
client=client,

    ).parsed

async def asyncio_detailed(
    country_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ListCountryZonesResponse200]:
    """ Get All Zones

     Use this API to get a further list of all the available zones within a country, along with their ids
    and details.

    The country ID must be passed as a path parameter to access this API.
    No other body parameters are required.

    #### Path:


    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/countries/show/4 	|

    Args:
        country_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCountryZonesResponse200]
     """


    kwargs = _get_kwargs(
        country_id=country_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    country_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | ListCountryZonesResponse200 | None:
    """ Get All Zones

     Use this API to get a further list of all the available zones within a country, along with their ids
    and details.

    The country ID must be passed as a path parameter to access this API.
    No other body parameters are required.

    #### Path:


    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/countries/show/4 	|

    Args:
        country_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCountryZonesResponse200
     """


    return (await asyncio_detailed(
        country_id=country_id,
client=client,

    )).parsed
