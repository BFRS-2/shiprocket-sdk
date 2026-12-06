from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_manifest_body import CreateManifestBody
from ...models.create_manifest_response_200 import CreateManifestResponse200
from ...models.error import Error
from ...models.error_create_manifest_400 import ErrorCreateManifest400
from typing import cast



def _get_kwargs(
    *,
    body: CreateManifestBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/manifests/generate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateManifestResponse200 | Error | ErrorCreateManifest400 | None:
    if response.status_code == 200:
        response_200 = CreateManifestResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorCreateManifest400.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateManifestResponse200 | Error | ErrorCreateManifest400]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateManifestBody,

) -> Response[CreateManifestResponse200 | Error | ErrorCreateManifest400]:
    """ Generate Manifest

     **What it does:** Generates the manifest for shipments and returns its download URL.

    **When to use it:** Use it after the AWB is assigned and the pickup is requested with
    [`requestPickup`](/api/v1/ops/requestPickup/).

    **Cost and side effects:** Creates a manifest for the shipments. No wallet charge. Shipments that
    fail the checks come back in `check_ids`. What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Using this API, you can generate the manifest for your order.
    This API generates the manifest and displays the download URL of the same.

    **Note:**
    - Multiple ids can also be passed as an array for bulk generation of manifests.
    - AWB must be assigned and pickup requested on the shipment id to generate manifest.

    Args:
        body (CreateManifestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateManifestResponse200 | Error | ErrorCreateManifest400]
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
    body: CreateManifestBody,

) -> CreateManifestResponse200 | Error | ErrorCreateManifest400 | None:
    """ Generate Manifest

     **What it does:** Generates the manifest for shipments and returns its download URL.

    **When to use it:** Use it after the AWB is assigned and the pickup is requested with
    [`requestPickup`](/api/v1/ops/requestPickup/).

    **Cost and side effects:** Creates a manifest for the shipments. No wallet charge. Shipments that
    fail the checks come back in `check_ids`. What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Using this API, you can generate the manifest for your order.
    This API generates the manifest and displays the download URL of the same.

    **Note:**
    - Multiple ids can also be passed as an array for bulk generation of manifests.
    - AWB must be assigned and pickup requested on the shipment id to generate manifest.

    Args:
        body (CreateManifestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateManifestResponse200 | Error | ErrorCreateManifest400
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateManifestBody,

) -> Response[CreateManifestResponse200 | Error | ErrorCreateManifest400]:
    """ Generate Manifest

     **What it does:** Generates the manifest for shipments and returns its download URL.

    **When to use it:** Use it after the AWB is assigned and the pickup is requested with
    [`requestPickup`](/api/v1/ops/requestPickup/).

    **Cost and side effects:** Creates a manifest for the shipments. No wallet charge. Shipments that
    fail the checks come back in `check_ids`. What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Using this API, you can generate the manifest for your order.
    This API generates the manifest and displays the download URL of the same.

    **Note:**
    - Multiple ids can also be passed as an array for bulk generation of manifests.
    - AWB must be assigned and pickup requested on the shipment id to generate manifest.

    Args:
        body (CreateManifestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateManifestResponse200 | Error | ErrorCreateManifest400]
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
    body: CreateManifestBody,

) -> CreateManifestResponse200 | Error | ErrorCreateManifest400 | None:
    """ Generate Manifest

     **What it does:** Generates the manifest for shipments and returns its download URL.

    **When to use it:** Use it after the AWB is assigned and the pickup is requested with
    [`requestPickup`](/api/v1/ops/requestPickup/).

    **Cost and side effects:** Creates a manifest for the shipments. No wallet charge. Shipments that
    fail the checks come back in `check_ids`. What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Using this API, you can generate the manifest for your order.
    This API generates the manifest and displays the download URL of the same.

    **Note:**
    - Multiple ids can also be passed as an array for bulk generation of manifests.
    - AWB must be assigned and pickup requested on the shipment id to generate manifest.

    Args:
        body (CreateManifestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateManifestResponse200 | Error | ErrorCreateManifest400
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
