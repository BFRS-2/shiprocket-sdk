from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_request_pickup_400 import ErrorRequestPickup400
from ...models.error_request_pickup_500 import ErrorRequestPickup500
from ...models.request_pickup_body import RequestPickupBody
from ...models.request_pickup_response_200 import RequestPickupResponse200
from typing import cast



def _get_kwargs(
    *,
    body: RequestPickupBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/courier/generate/pickup",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200 | None:
    if response.status_code == 200:
        response_200 = RequestPickupResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorRequestPickup400.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = ErrorRequestPickup500.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RequestPickupBody,

) -> Response[Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200]:
    """ Request for Shipment Pickup

     **What it does:** Asks the courier to pick up one or more shipments that already have an AWB.

    **When to use it:** Use it after [`assignAwb`](/api/v1/ops/assignAwb/) succeeds, then call
    [`createManifest`](/api/v1/ops/createManifest/).

    **Cost and side effects:** Books a real courier visit to your pickup address. No wallet charge is
    documented. A shipment already in the pickup queue is refused with `400` `Already in Pickup Queue.`,
    so a repeat cannot book a second pickup ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a pickup request for your order shipment. The API returns the pickup status
    along with the estimated pickup time.
    You will have to call the 'Generate Manifest' API after the successful response of this API.

    **Note:**

    *   The AWB must be already generated for the shipment id to generate the pickup request.
    *   You can pass one shipment_id or several; when more than one is sent, the pickup requests are
    processed in the background.
    *   In case the pickup_date falls on a holiday or Sunday, the shipment will be booked for the next
    available date.

    Args:
        body (RequestPickupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200]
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
    body: RequestPickupBody,

) -> Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200 | None:
    """ Request for Shipment Pickup

     **What it does:** Asks the courier to pick up one or more shipments that already have an AWB.

    **When to use it:** Use it after [`assignAwb`](/api/v1/ops/assignAwb/) succeeds, then call
    [`createManifest`](/api/v1/ops/createManifest/).

    **Cost and side effects:** Books a real courier visit to your pickup address. No wallet charge is
    documented. A shipment already in the pickup queue is refused with `400` `Already in Pickup Queue.`,
    so a repeat cannot book a second pickup ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a pickup request for your order shipment. The API returns the pickup status
    along with the estimated pickup time.
    You will have to call the 'Generate Manifest' API after the successful response of this API.

    **Note:**

    *   The AWB must be already generated for the shipment id to generate the pickup request.
    *   You can pass one shipment_id or several; when more than one is sent, the pickup requests are
    processed in the background.
    *   In case the pickup_date falls on a holiday or Sunday, the shipment will be booked for the next
    available date.

    Args:
        body (RequestPickupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RequestPickupBody,

) -> Response[Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200]:
    """ Request for Shipment Pickup

     **What it does:** Asks the courier to pick up one or more shipments that already have an AWB.

    **When to use it:** Use it after [`assignAwb`](/api/v1/ops/assignAwb/) succeeds, then call
    [`createManifest`](/api/v1/ops/createManifest/).

    **Cost and side effects:** Books a real courier visit to your pickup address. No wallet charge is
    documented. A shipment already in the pickup queue is refused with `400` `Already in Pickup Queue.`,
    so a repeat cannot book a second pickup ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a pickup request for your order shipment. The API returns the pickup status
    along with the estimated pickup time.
    You will have to call the 'Generate Manifest' API after the successful response of this API.

    **Note:**

    *   The AWB must be already generated for the shipment id to generate the pickup request.
    *   You can pass one shipment_id or several; when more than one is sent, the pickup requests are
    processed in the background.
    *   In case the pickup_date falls on a holiday or Sunday, the shipment will be booked for the next
    available date.

    Args:
        body (RequestPickupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200]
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
    body: RequestPickupBody,

) -> Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200 | None:
    """ Request for Shipment Pickup

     **What it does:** Asks the courier to pick up one or more shipments that already have an AWB.

    **When to use it:** Use it after [`assignAwb`](/api/v1/ops/assignAwb/) succeeds, then call
    [`createManifest`](/api/v1/ops/createManifest/).

    **Cost and side effects:** Books a real courier visit to your pickup address. No wallet charge is
    documented. A shipment already in the pickup queue is refused with `400` `Already in Pickup Queue.`,
    so a repeat cannot book a second pickup ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a pickup request for your order shipment. The API returns the pickup status
    along with the estimated pickup time.
    You will have to call the 'Generate Manifest' API after the successful response of this API.

    **Note:**

    *   The AWB must be already generated for the shipment id to generate the pickup request.
    *   You can pass one shipment_id or several; when more than one is sent, the pickup requests are
    processed in the background.
    *   In case the pickup_date falls on a holiday or Sunday, the shipment will be booked for the next
    available date.

    Args:
        body (RequestPickupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorRequestPickup400 | ErrorRequestPickup500 | RequestPickupResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
