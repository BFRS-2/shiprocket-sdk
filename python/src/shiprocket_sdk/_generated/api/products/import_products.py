from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_import_products_422 import ErrorImportProducts422
from ...models.import_products_body import ImportProductsBody
from ...models.import_products_response_200 import ImportProductsResponse200
from typing import cast



def _get_kwargs(
    *,
    body: ImportProductsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/products/import",
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorImportProducts422 | ImportProductsResponse200 | None:
    if response.status_code == 200:
        response_200 = ImportProductsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = ErrorImportProducts422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorImportProducts422 | ImportProductsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportProductsBody,

) -> Response[Error | ErrorImportProducts422 | ImportProductsResponse200]:
    """ Bulk Import Products

     **What it does:** Imports products in bulk from a CSV file and returns an import id.

    **When to use it:** Use it for bulk uploads. Get the CSV layout from
    [`getProductImportSample`](/api/v1/ops/getProductImportSample/) and the result from
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Creates products. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to import your products in bulk from a .csv file.
    No parameters are required. Choose the target file as required. You will receive an import id upon
    successful import operation.

    Args:
        body (ImportProductsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorImportProducts422 | ImportProductsResponse200]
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
    body: ImportProductsBody,

) -> Error | ErrorImportProducts422 | ImportProductsResponse200 | None:
    """ Bulk Import Products

     **What it does:** Imports products in bulk from a CSV file and returns an import id.

    **When to use it:** Use it for bulk uploads. Get the CSV layout from
    [`getProductImportSample`](/api/v1/ops/getProductImportSample/) and the result from
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Creates products. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to import your products in bulk from a .csv file.
    No parameters are required. Choose the target file as required. You will receive an import id upon
    successful import operation.

    Args:
        body (ImportProductsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorImportProducts422 | ImportProductsResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportProductsBody,

) -> Response[Error | ErrorImportProducts422 | ImportProductsResponse200]:
    """ Bulk Import Products

     **What it does:** Imports products in bulk from a CSV file and returns an import id.

    **When to use it:** Use it for bulk uploads. Get the CSV layout from
    [`getProductImportSample`](/api/v1/ops/getProductImportSample/) and the result from
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Creates products. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to import your products in bulk from a .csv file.
    No parameters are required. Choose the target file as required. You will receive an import id upon
    successful import operation.

    Args:
        body (ImportProductsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorImportProducts422 | ImportProductsResponse200]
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
    body: ImportProductsBody,

) -> Error | ErrorImportProducts422 | ImportProductsResponse200 | None:
    """ Bulk Import Products

     **What it does:** Imports products in bulk from a CSV file and returns an import id.

    **When to use it:** Use it for bulk uploads. Get the CSV layout from
    [`getProductImportSample`](/api/v1/ops/getProductImportSample/) and the result from
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Creates products. No wallet charge. What a repeat of the same request
    does is not documented ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to import your products in bulk from a .csv file.
    No parameters are required. Choose the target file as required. You will receive an import id upon
    successful import operation.

    Args:
        body (ImportProductsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorImportProducts422 | ImportProductsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
