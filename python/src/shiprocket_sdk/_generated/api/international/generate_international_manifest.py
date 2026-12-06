from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_generate_international_manifest_400 import ErrorGenerateInternationalManifest400
from ...models.generate_international_manifest_body import GenerateInternationalManifestBody
from ...models.generate_international_manifest_response_200 import GenerateInternationalManifestResponse200
from typing import cast



def _get_kwargs(
    *,
    body: GenerateInternationalManifestBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/international/manifests/generate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200 | None:
    if response.status_code == 200:
        response_200 = GenerateInternationalManifestResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorGenerateInternationalManifest400.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateInternationalManifestBody,

) -> Response[Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200]:
    """ Manifest Generation

     **What it does:** Generates the manifest for international shipments and returns its URL.

    **When to use it:** Use it after the pickup is requested with
    [`requestPickup`](/api/v1/ops/requestPickup/).

    **Cost and side effects:** Creates a manifest. No wallet charge. Shipments that are not ready come
    back in `check_ids`. What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to generate the manifest for your international shipments. Pass the shipment ids in
    `shipment_id` as an array (a single id is also accepted); the response carries the manifest URL.

    **Note:**

    *   Request the pickup first. The manifest is generated only when every shipment is in a pickup-
    booked, pickup-scheduled, pickup-rescheduled, out-for-pickup or pickup-exception state; otherwise no
    manifest is generated and the ids that are not ready are returned in `check_ids`.
    *   Return and hyperlocal shipments cannot be manifested; their ids are returned in `check_ids`.

    Args:
        body (GenerateInternationalManifestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200]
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
    body: GenerateInternationalManifestBody,

) -> Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200 | None:
    """ Manifest Generation

     **What it does:** Generates the manifest for international shipments and returns its URL.

    **When to use it:** Use it after the pickup is requested with
    [`requestPickup`](/api/v1/ops/requestPickup/).

    **Cost and side effects:** Creates a manifest. No wallet charge. Shipments that are not ready come
    back in `check_ids`. What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to generate the manifest for your international shipments. Pass the shipment ids in
    `shipment_id` as an array (a single id is also accepted); the response carries the manifest URL.

    **Note:**

    *   Request the pickup first. The manifest is generated only when every shipment is in a pickup-
    booked, pickup-scheduled, pickup-rescheduled, out-for-pickup or pickup-exception state; otherwise no
    manifest is generated and the ids that are not ready are returned in `check_ids`.
    *   Return and hyperlocal shipments cannot be manifested; their ids are returned in `check_ids`.

    Args:
        body (GenerateInternationalManifestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateInternationalManifestBody,

) -> Response[Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200]:
    """ Manifest Generation

     **What it does:** Generates the manifest for international shipments and returns its URL.

    **When to use it:** Use it after the pickup is requested with
    [`requestPickup`](/api/v1/ops/requestPickup/).

    **Cost and side effects:** Creates a manifest. No wallet charge. Shipments that are not ready come
    back in `check_ids`. What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to generate the manifest for your international shipments. Pass the shipment ids in
    `shipment_id` as an array (a single id is also accepted); the response carries the manifest URL.

    **Note:**

    *   Request the pickup first. The manifest is generated only when every shipment is in a pickup-
    booked, pickup-scheduled, pickup-rescheduled, out-for-pickup or pickup-exception state; otherwise no
    manifest is generated and the ids that are not ready are returned in `check_ids`.
    *   Return and hyperlocal shipments cannot be manifested; their ids are returned in `check_ids`.

    Args:
        body (GenerateInternationalManifestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200]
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
    body: GenerateInternationalManifestBody,

) -> Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200 | None:
    """ Manifest Generation

     **What it does:** Generates the manifest for international shipments and returns its URL.

    **When to use it:** Use it after the pickup is requested with
    [`requestPickup`](/api/v1/ops/requestPickup/).

    **Cost and side effects:** Creates a manifest. No wallet charge. Shipments that are not ready come
    back in `check_ids`. What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to generate the manifest for your international shipments. Pass the shipment ids in
    `shipment_id` as an array (a single id is also accepted); the response carries the manifest URL.

    **Note:**

    *   Request the pickup first. The manifest is generated only when every shipment is in a pickup-
    booked, pickup-scheduled, pickup-rescheduled, out-for-pickup or pickup-exception state; otherwise no
    manifest is generated and the ids that are not ready are returned in `check_ids`.
    *   Return and hyperlocal shipments cannot be manifested; their ids are returned in `check_ids`.

    Args:
        body (GenerateInternationalManifestBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGenerateInternationalManifest400 | GenerateInternationalManifestResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
