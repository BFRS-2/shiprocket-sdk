from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_minimal import ErrorMinimal
from ...models.error_validation_minimal import ErrorValidationMinimal
from ...models.import_orders_body import ImportOrdersBody
from ...models.import_orders_response_200 import ImportOrdersResponse200
from typing import cast



def _get_kwargs(
    *,
    body: ImportOrdersBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/import",
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200 | None:
    if response.status_code == 200:
        response_200 = ImportOrdersResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorMinimal.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportOrdersBody,

) -> Response[Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200]:
    """ Import Orders in Bulk

     **What it does:** Imports orders in bulk from a CSV file and adds them to your account.

    **When to use it:** Use it for bulk uploads. Check the result with
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Creates one order per CSV row. No wallet charge is documented. What a
    repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)). Look the orders up with [`listOrders`](/api/v1/ops/listOrders/)
    before you upload the same file again.

    **How to undo:** Cannot be undone through the API.

    Use this API to import orders in bulk to your Shiprocket account from an existing '.csv' file. The
    imported orders are automatically added to your panel.

    Args:
        body (ImportOrdersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200]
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
    body: ImportOrdersBody,

) -> Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200 | None:
    """ Import Orders in Bulk

     **What it does:** Imports orders in bulk from a CSV file and adds them to your account.

    **When to use it:** Use it for bulk uploads. Check the result with
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Creates one order per CSV row. No wallet charge is documented. What a
    repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)). Look the orders up with [`listOrders`](/api/v1/ops/listOrders/)
    before you upload the same file again.

    **How to undo:** Cannot be undone through the API.

    Use this API to import orders in bulk to your Shiprocket account from an existing '.csv' file. The
    imported orders are automatically added to your panel.

    Args:
        body (ImportOrdersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportOrdersBody,

) -> Response[Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200]:
    """ Import Orders in Bulk

     **What it does:** Imports orders in bulk from a CSV file and adds them to your account.

    **When to use it:** Use it for bulk uploads. Check the result with
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Creates one order per CSV row. No wallet charge is documented. What a
    repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)). Look the orders up with [`listOrders`](/api/v1/ops/listOrders/)
    before you upload the same file again.

    **How to undo:** Cannot be undone through the API.

    Use this API to import orders in bulk to your Shiprocket account from an existing '.csv' file. The
    imported orders are automatically added to your panel.

    Args:
        body (ImportOrdersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200]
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
    body: ImportOrdersBody,

) -> Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200 | None:
    """ Import Orders in Bulk

     **What it does:** Imports orders in bulk from a CSV file and adds them to your account.

    **When to use it:** Use it for bulk uploads. Check the result with
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Creates one order per CSV row. No wallet charge is documented. What a
    repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)). Look the orders up with [`listOrders`](/api/v1/ops/listOrders/)
    before you upload the same file again.

    **How to undo:** Cannot be undone through the API.

    Use this API to import orders in bulk to your Shiprocket account from an existing '.csv' file. The
    imported orders are automatically added to your panel.

    Args:
        body (ImportOrdersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | ErrorValidationMinimal | ImportOrdersResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
