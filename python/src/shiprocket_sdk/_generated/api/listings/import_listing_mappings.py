from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_import_listing_mappings_400 import ErrorImportListingMappings400
from ...models.import_listing_mappings_body import ImportListingMappingsBody
from ...models.import_listing_mappings_response_200 import ImportListingMappingsResponse200
from typing import cast



def _get_kwargs(
    *,
    body: ImportListingMappingsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/listings/import",
    }

    _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200 | None:
    if response.status_code == 200:
        response_200 = ImportListingMappingsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorImportListingMappings400.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportListingMappingsBody,

) -> Response[Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200]:
    """ Import Catalog Mappings

     **What it does:** Imports channel-to-master catalogue mappings from a CSV file.

    **When to use it:** Use it for bulk mapping. Get the layout from
    [`getListingImportSample`](/api/v1/ops/getListingImportSample/) and the result from
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Changes catalogue mappings. No wallet charge. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to import a CSV file containing channel catalogue to the master catalogue mappings.

    No other body parameters are required.

    Args:
        body (ImportListingMappingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200]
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
    body: ImportListingMappingsBody,

) -> Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200 | None:
    """ Import Catalog Mappings

     **What it does:** Imports channel-to-master catalogue mappings from a CSV file.

    **When to use it:** Use it for bulk mapping. Get the layout from
    [`getListingImportSample`](/api/v1/ops/getListingImportSample/) and the result from
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Changes catalogue mappings. No wallet charge. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to import a CSV file containing channel catalogue to the master catalogue mappings.

    No other body parameters are required.

    Args:
        body (ImportListingMappingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportListingMappingsBody,

) -> Response[Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200]:
    """ Import Catalog Mappings

     **What it does:** Imports channel-to-master catalogue mappings from a CSV file.

    **When to use it:** Use it for bulk mapping. Get the layout from
    [`getListingImportSample`](/api/v1/ops/getListingImportSample/) and the result from
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Changes catalogue mappings. No wallet charge. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to import a CSV file containing channel catalogue to the master catalogue mappings.

    No other body parameters are required.

    Args:
        body (ImportListingMappingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200]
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
    body: ImportListingMappingsBody,

) -> Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200 | None:
    """ Import Catalog Mappings

     **What it does:** Imports channel-to-master catalogue mappings from a CSV file.

    **When to use it:** Use it for bulk mapping. Get the layout from
    [`getListingImportSample`](/api/v1/ops/getListingImportSample/) and the result from
    [`getImportResults`](/api/v1/ops/getImportResults/).

    **Cost and side effects:** Changes catalogue mappings. No wallet charge. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to import a CSV file containing channel catalogue to the master catalogue mappings.

    No other body parameters are required.

    Args:
        body (ImportListingMappingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorImportListingMappings400 | ImportListingMappingsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
