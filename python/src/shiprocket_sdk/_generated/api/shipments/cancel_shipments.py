from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.cancel_shipments_body import CancelShipmentsBody
from ...models.cancel_shipments_response_200 import CancelShipmentsResponse200
from ...models.cancel_shipments_response_204 import CancelShipmentsResponse204
from ...models.error import Error
from ...models.error_validation import ErrorValidation
from typing import cast



def _get_kwargs(
    *,
    body: CancelShipmentsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/cancel/shipment/awbs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation | None:
    if response.status_code == 200:
        response_200 = CancelShipmentsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 204:
        response_204 = CancelShipmentsResponse204.from_dict(response.json())



        return response_204

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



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
        response_422 = ErrorValidation.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CancelShipmentsBody,

) -> Response[CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation]:
    """ Cancel a Shipment

     **What it does:** Cancels shipments by AWB, before they are Out for Pickup.

    **When to use it:** Use it when a shipment will not be sent. Read it with
    [`getShipment`](/api/v1/ops/getShipment/) first.

    **Cost and side effects:** Cancels the shipment with the courier and releases its AWB; the order
    goes back to New so you can assign a courier again. No wallet charge. The response may say only that
    cancellation is in progress, so read each shipment afterwards to confirm. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    **Cancellation and refunds:** The charge applied to the AWB is credited to your wallet: at once when
    the shipment has only an AWB, otherwise when the courier confirms the cancellation (the response
    then says the cancellation is in progress). Shipments already picked up, and AWBs that already
    received a freight refund, are not cancelled (`AWB cannot be cancelled`) ([Cancellation and
    refunds](/guides/order-lifecycle/#cancellation-and-refunds)).

    Use this API to cancel a created shipment before the "Out for Pickup" state. Multiple AWBs can be
    passed together as an array to cancel them simultaneously.

    **Limit: 500 AWBs per call** — 100 when the shipments are cancelled in real time (for example when
    the batch includes a Cash Collection shipment); a larger batch answers 400 'can not process greater
    than 100 orders.'

    Args:
        body (CancelShipmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation]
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
    body: CancelShipmentsBody,

) -> CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation | None:
    """ Cancel a Shipment

     **What it does:** Cancels shipments by AWB, before they are Out for Pickup.

    **When to use it:** Use it when a shipment will not be sent. Read it with
    [`getShipment`](/api/v1/ops/getShipment/) first.

    **Cost and side effects:** Cancels the shipment with the courier and releases its AWB; the order
    goes back to New so you can assign a courier again. No wallet charge. The response may say only that
    cancellation is in progress, so read each shipment afterwards to confirm. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    **Cancellation and refunds:** The charge applied to the AWB is credited to your wallet: at once when
    the shipment has only an AWB, otherwise when the courier confirms the cancellation (the response
    then says the cancellation is in progress). Shipments already picked up, and AWBs that already
    received a freight refund, are not cancelled (`AWB cannot be cancelled`) ([Cancellation and
    refunds](/guides/order-lifecycle/#cancellation-and-refunds)).

    Use this API to cancel a created shipment before the "Out for Pickup" state. Multiple AWBs can be
    passed together as an array to cancel them simultaneously.

    **Limit: 500 AWBs per call** — 100 when the shipments are cancelled in real time (for example when
    the batch includes a Cash Collection shipment); a larger batch answers 400 'can not process greater
    than 100 orders.'

    Args:
        body (CancelShipmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CancelShipmentsBody,

) -> Response[CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation]:
    """ Cancel a Shipment

     **What it does:** Cancels shipments by AWB, before they are Out for Pickup.

    **When to use it:** Use it when a shipment will not be sent. Read it with
    [`getShipment`](/api/v1/ops/getShipment/) first.

    **Cost and side effects:** Cancels the shipment with the courier and releases its AWB; the order
    goes back to New so you can assign a courier again. No wallet charge. The response may say only that
    cancellation is in progress, so read each shipment afterwards to confirm. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    **Cancellation and refunds:** The charge applied to the AWB is credited to your wallet: at once when
    the shipment has only an AWB, otherwise when the courier confirms the cancellation (the response
    then says the cancellation is in progress). Shipments already picked up, and AWBs that already
    received a freight refund, are not cancelled (`AWB cannot be cancelled`) ([Cancellation and
    refunds](/guides/order-lifecycle/#cancellation-and-refunds)).

    Use this API to cancel a created shipment before the "Out for Pickup" state. Multiple AWBs can be
    passed together as an array to cancel them simultaneously.

    **Limit: 500 AWBs per call** — 100 when the shipments are cancelled in real time (for example when
    the batch includes a Cash Collection shipment); a larger batch answers 400 'can not process greater
    than 100 orders.'

    Args:
        body (CancelShipmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation]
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
    body: CancelShipmentsBody,

) -> CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation | None:
    """ Cancel a Shipment

     **What it does:** Cancels shipments by AWB, before they are Out for Pickup.

    **When to use it:** Use it when a shipment will not be sent. Read it with
    [`getShipment`](/api/v1/ops/getShipment/) first.

    **Cost and side effects:** Cancels the shipment with the courier and releases its AWB; the order
    goes back to New so you can assign a courier again. No wallet charge. The response may say only that
    cancellation is in progress, so read each shipment afterwards to confirm. What a repeat of the same
    request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    **Cancellation and refunds:** The charge applied to the AWB is credited to your wallet: at once when
    the shipment has only an AWB, otherwise when the courier confirms the cancellation (the response
    then says the cancellation is in progress). Shipments already picked up, and AWBs that already
    received a freight refund, are not cancelled (`AWB cannot be cancelled`) ([Cancellation and
    refunds](/guides/order-lifecycle/#cancellation-and-refunds)).

    Use this API to cancel a created shipment before the "Out for Pickup" state. Multiple AWBs can be
    passed together as an array to cancel them simultaneously.

    **Limit: 500 AWBs per call** — 100 when the shipments are cancelled in real time (for example when
    the batch includes a Cash Collection shipment); a larger batch answers 400 'can not process greater
    than 100 orders.'

    Args:
        body (CancelShipmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelShipmentsResponse200 | CancelShipmentsResponse204 | Error | ErrorValidation
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
