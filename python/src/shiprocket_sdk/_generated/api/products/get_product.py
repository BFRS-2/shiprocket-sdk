from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_get_product_400 import ErrorGetProduct400
from ...models.error_validation import ErrorValidation
from ...models.get_product_response_200 import GetProductResponse200
from typing import cast



def _get_kwargs(
    product_id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/products/show/{product_id}".format(product_id=quote(str(product_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200 | None:
    if response.status_code == 200:
        response_200 = GetProductResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorGetProduct400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = ErrorValidation.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200]:
    """ Get Specific Product Details

     Use this API to get the details of a specific product. The product details will be displayed in JSON
    format.

    You need to pass the product id in the endpoint URL for the successful call of the API. No other
    body parameters are required.

    #### Path:


    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/products/show/17484610            |

    Args:
        product_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200]
     """


    kwargs = _get_kwargs(
        product_id=product_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    product_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200 | None:
    """ Get Specific Product Details

     Use this API to get the details of a specific product. The product details will be displayed in JSON
    format.

    You need to pass the product id in the endpoint URL for the successful call of the API. No other
    body parameters are required.

    #### Path:


    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/products/show/17484610            |

    Args:
        product_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200
     """


    return sync_detailed(
        product_id=product_id,
client=client,

    ).parsed

async def asyncio_detailed(
    product_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200]:
    """ Get Specific Product Details

     Use this API to get the details of a specific product. The product details will be displayed in JSON
    format.

    You need to pass the product id in the endpoint URL for the successful call of the API. No other
    body parameters are required.

    #### Path:


    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/products/show/17484610            |

    Args:
        product_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200]
     """


    kwargs = _get_kwargs(
        product_id=product_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    product_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200 | None:
    """ Get Specific Product Details

     Use this API to get the details of a specific product. The product details will be displayed in JSON
    format.

    You need to pass the product id in the endpoint URL for the successful call of the API. No other
    body parameters are required.

    #### Path:


    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/products/show/17484610            |

    Args:
        product_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGetProduct400 | ErrorValidation | GetProductResponse200
     """


    return (await asyncio_detailed(
        product_id=product_id,
client=client,

    )).parsed
