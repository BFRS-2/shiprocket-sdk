from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_product_body import CreateProductBody
from ...models.create_product_response_201 import CreateProductResponse201
from ...models.error import Error
from ...models.error_validation_minimal import ErrorValidationMinimal
from typing import cast



def _get_kwargs(
    *,
    body: CreateProductBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/products",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateProductResponse201 | Error | ErrorValidationMinimal | None:
    if response.status_code == 201:
        response_201 = CreateProductResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 422:
        response_422 = ErrorValidationMinimal.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateProductResponse201 | Error | ErrorValidationMinimal]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateProductBody,

) -> Response[CreateProductResponse201 | Error | ErrorValidationMinimal]:
    """ Add New Products

     **What it does:** Adds a product to your catalogue.

    **When to use it:** Use it to add a new product; `sku` must be unique, so check
    [`listProducts`](/api/v1/ops/listProducts/) first.

    **Cost and side effects:** Creates a product. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to add a new product to your Shiprocket account.
    Provide the required product details and any additional info to successfully add a new product to
    your product list.

    **Notes:**

    - 'sku' Id has to be unique. It cannot be the same as an existing sku.

    - In case no category code is added, the code should be default.

    - 'type' field should be either 'Single' or 'Combo'. At present every product is stored as Single.

    Args:
        body (CreateProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateProductResponse201 | Error | ErrorValidationMinimal]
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
    body: CreateProductBody,

) -> CreateProductResponse201 | Error | ErrorValidationMinimal | None:
    """ Add New Products

     **What it does:** Adds a product to your catalogue.

    **When to use it:** Use it to add a new product; `sku` must be unique, so check
    [`listProducts`](/api/v1/ops/listProducts/) first.

    **Cost and side effects:** Creates a product. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to add a new product to your Shiprocket account.
    Provide the required product details and any additional info to successfully add a new product to
    your product list.

    **Notes:**

    - 'sku' Id has to be unique. It cannot be the same as an existing sku.

    - In case no category code is added, the code should be default.

    - 'type' field should be either 'Single' or 'Combo'. At present every product is stored as Single.

    Args:
        body (CreateProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateProductResponse201 | Error | ErrorValidationMinimal
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateProductBody,

) -> Response[CreateProductResponse201 | Error | ErrorValidationMinimal]:
    """ Add New Products

     **What it does:** Adds a product to your catalogue.

    **When to use it:** Use it to add a new product; `sku` must be unique, so check
    [`listProducts`](/api/v1/ops/listProducts/) first.

    **Cost and side effects:** Creates a product. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to add a new product to your Shiprocket account.
    Provide the required product details and any additional info to successfully add a new product to
    your product list.

    **Notes:**

    - 'sku' Id has to be unique. It cannot be the same as an existing sku.

    - In case no category code is added, the code should be default.

    - 'type' field should be either 'Single' or 'Combo'. At present every product is stored as Single.

    Args:
        body (CreateProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateProductResponse201 | Error | ErrorValidationMinimal]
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
    body: CreateProductBody,

) -> CreateProductResponse201 | Error | ErrorValidationMinimal | None:
    """ Add New Products

     **What it does:** Adds a product to your catalogue.

    **When to use it:** Use it to add a new product; `sku` must be unique, so check
    [`listProducts`](/api/v1/ops/listProducts/) first.

    **Cost and side effects:** Creates a product. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to add a new product to your Shiprocket account.
    Provide the required product details and any additional info to successfully add a new product to
    your product list.

    **Notes:**

    - 'sku' Id has to be unique. It cannot be the same as an existing sku.

    - In case no category code is added, the code should be default.

    - 'type' field should be either 'Single' or 'Combo'. At present every product is stored as Single.

    Args:
        body (CreateProductBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateProductResponse201 | Error | ErrorValidationMinimal
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
