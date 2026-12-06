from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.convert_to_qc_product_body import ConvertToQcProductBody
from ...models.convert_to_qc_product_response_200 import ConvertToQcProductResponse200
from ...models.error import Error
from ...models.error_validation import ErrorValidation
from typing import cast



def _get_kwargs(
    product_id: str,
    *,
    body: ConvertToQcProductBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/products/qc-product-update/{product_id}".format(product_id=quote(str(product_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ConvertToQcProductResponse200 | Error | ErrorValidation | None:
    if response.status_code == 200:
        response_200 = ConvertToQcProductResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ConvertToQcProductResponse200 | Error | ErrorValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ConvertToQcProductBody,

) -> Response[ConvertToQcProductResponse200 | Error | ErrorValidation]:
    """ Convert to QC Product

     **What it does:** Converts an existing product into a QC product.

    **When to use it:** Use it with the product `id` from [`listProducts`](/api/v1/ops/listProducts/) or
    [`getProduct`](/api/v1/ops/getProduct/).

    **Cost and side effects:** Changes the product. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to convert an existing product to a QC product. The {productID} will be the "id" from
    the "[Get All Products](/api/v1/#tag/products/GET/products)" or "[Get Specific Product
    Details](/api/v1/#tag/products/GET/products/show/{product_id})" API.

    Args:
        product_id (str):
        body (ConvertToQcProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConvertToQcProductResponse200 | Error | ErrorValidation]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ConvertToQcProductBody,

) -> ConvertToQcProductResponse200 | Error | ErrorValidation | None:
    """ Convert to QC Product

     **What it does:** Converts an existing product into a QC product.

    **When to use it:** Use it with the product `id` from [`listProducts`](/api/v1/ops/listProducts/) or
    [`getProduct`](/api/v1/ops/getProduct/).

    **Cost and side effects:** Changes the product. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to convert an existing product to a QC product. The {productID} will be the "id" from
    the "[Get All Products](/api/v1/#tag/products/GET/products)" or "[Get Specific Product
    Details](/api/v1/#tag/products/GET/products/show/{product_id})" API.

    Args:
        product_id (str):
        body (ConvertToQcProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConvertToQcProductResponse200 | Error | ErrorValidation
     """


    return sync_detailed(
        product_id=product_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ConvertToQcProductBody,

) -> Response[ConvertToQcProductResponse200 | Error | ErrorValidation]:
    """ Convert to QC Product

     **What it does:** Converts an existing product into a QC product.

    **When to use it:** Use it with the product `id` from [`listProducts`](/api/v1/ops/listProducts/) or
    [`getProduct`](/api/v1/ops/getProduct/).

    **Cost and side effects:** Changes the product. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to convert an existing product to a QC product. The {productID} will be the "id" from
    the "[Get All Products](/api/v1/#tag/products/GET/products)" or "[Get Specific Product
    Details](/api/v1/#tag/products/GET/products/show/{product_id})" API.

    Args:
        product_id (str):
        body (ConvertToQcProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConvertToQcProductResponse200 | Error | ErrorValidation]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ConvertToQcProductBody,

) -> ConvertToQcProductResponse200 | Error | ErrorValidation | None:
    """ Convert to QC Product

     **What it does:** Converts an existing product into a QC product.

    **When to use it:** Use it with the product `id` from [`listProducts`](/api/v1/ops/listProducts/) or
    [`getProduct`](/api/v1/ops/getProduct/).

    **Cost and side effects:** Changes the product. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to convert an existing product to a QC product. The {productID} will be the "id" from
    the "[Get All Products](/api/v1/#tag/products/GET/products)" or "[Get Specific Product
    Details](/api/v1/#tag/products/GET/products/show/{product_id})" API.

    Args:
        product_id (str):
        body (ConvertToQcProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConvertToQcProductResponse200 | Error | ErrorValidation
     """


    return (await asyncio_detailed(
        product_id=product_id,
client=client,
body=body,

    )).parsed
