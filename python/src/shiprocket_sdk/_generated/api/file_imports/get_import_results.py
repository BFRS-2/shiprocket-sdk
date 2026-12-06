from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_minimal import ErrorMinimal
from ...models.get_import_results_response_200 import GetImportResultsResponse200
from typing import cast



def _get_kwargs(
    import_id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/errors/{import_id}/check".format(import_id=quote(str(import_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorMinimal | GetImportResultsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetImportResultsResponse200.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = ErrorMinimal.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorMinimal | GetImportResultsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    import_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ErrorMinimal | GetImportResultsResponse200]:
    """ Get File import Results

     Check the import response of various file imports for any error, including bulk order imports,
    products and product listings.

    You will have to pass the file import id as a path parameter in the endpoint URL. This id is
    provided at the time of importing the file.
    No other body parameters are required.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/errors/20212061/check 	|

    Args:
        import_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | GetImportResultsResponse200]
     """


    kwargs = _get_kwargs(
        import_id=import_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    import_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | ErrorMinimal | GetImportResultsResponse200 | None:
    """ Get File import Results

     Check the import response of various file imports for any error, including bulk order imports,
    products and product listings.

    You will have to pass the file import id as a path parameter in the endpoint URL. This id is
    provided at the time of importing the file.
    No other body parameters are required.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/errors/20212061/check 	|

    Args:
        import_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | GetImportResultsResponse200
     """


    return sync_detailed(
        import_id=import_id,
client=client,

    ).parsed

async def asyncio_detailed(
    import_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ErrorMinimal | GetImportResultsResponse200]:
    """ Get File import Results

     Check the import response of various file imports for any error, including bulk order imports,
    products and product listings.

    You will have to pass the file import id as a path parameter in the endpoint URL. This id is
    provided at the time of importing the file.
    No other body parameters are required.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/errors/20212061/check 	|

    Args:
        import_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | GetImportResultsResponse200]
     """


    kwargs = _get_kwargs(
        import_id=import_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    import_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | ErrorMinimal | GetImportResultsResponse200 | None:
    """ Get File import Results

     Check the import response of various file imports for any error, including bulk order imports,
    products and product listings.

    You will have to pass the file import id as a path parameter in the endpoint URL. This id is
    provided at the time of importing the file.
    No other body parameters are required.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/errors/20212061/check 	|

    Args:
        import_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | GetImportResultsResponse200
     """


    return (await asyncio_detailed(
        import_id=import_id,
client=client,

    )).parsed
