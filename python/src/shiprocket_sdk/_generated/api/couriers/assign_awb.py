from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.assign_awb_body import AssignAwbBody
from ...models.assign_awb_response_200 import AssignAwbResponse200
from ...models.error import Error
from ...models.error_assign_awb_400 import ErrorAssignAwb400
from ...models.error_assign_awb_404 import ErrorAssignAwb404
from ...models.error_assign_awb_422 import ErrorAssignAwb422
from typing import cast



def _get_kwargs(
    *,
    body: AssignAwbBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/courier/assign/awb",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422 | None:
    if response.status_code == 200:
        response_200 = AssignAwbResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorAssignAwb400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ErrorAssignAwb404.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = ErrorAssignAwb422.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AssignAwbBody,

) -> Response[AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422]:
    """ Generate AWB for Shipment

     **What it does:** Assigns a courier and an AWB to a shipment.

    **When to use it:** Use it after the order is created, with its `shipment_id`; to choose the
    courier, get a `courier_id` from [`checkServiceability`](/api/v1/ops/checkServiceability/). Read the
    shipment with [`getShipment`](/api/v1/ops/getShipment/) first and do not call it when `awb` is
    already set. To see what each courier will cost before you are charged, quote first with
    `checkServiceability` ([Quote before you buy](/guides/order-lifecycle/#quote-before-you-buy)).

    **Cost and side effects:** Books the courier and charges the shipment's freight to your wallet. A
    minimum wallet balance is needed: below it, no AWB is assigned and the `200` response carries
    `status_code: 350` ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). A second
    assignment charges the wallet again, so never retry blindly ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cancel the shipment with [`cancelShipments`](/api/v1/ops/cancelShipments/) before
    it is Out for Pickup.

    **Cancellation and refunds:** With `status: "reassign"`, the charge applied to the previous AWB is
    credited to your wallet at once and the charge for the new AWB is debited; the passbook shows the
    credit as "Awb Re-Assigned to …; Freight Charges Reversed" ([Cancellation and
    refunds](/guides/order-lifecycle/#cancellation-and-refunds)).

    This API can be used to assign the AWB (Air Waybill Number) to your shipment. The AWB is a unique
    number that helps you track the shipment and get details about it.

    Args:
        body (AssignAwbBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422]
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
    body: AssignAwbBody,

) -> AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422 | None:
    """ Generate AWB for Shipment

     **What it does:** Assigns a courier and an AWB to a shipment.

    **When to use it:** Use it after the order is created, with its `shipment_id`; to choose the
    courier, get a `courier_id` from [`checkServiceability`](/api/v1/ops/checkServiceability/). Read the
    shipment with [`getShipment`](/api/v1/ops/getShipment/) first and do not call it when `awb` is
    already set. To see what each courier will cost before you are charged, quote first with
    `checkServiceability` ([Quote before you buy](/guides/order-lifecycle/#quote-before-you-buy)).

    **Cost and side effects:** Books the courier and charges the shipment's freight to your wallet. A
    minimum wallet balance is needed: below it, no AWB is assigned and the `200` response carries
    `status_code: 350` ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). A second
    assignment charges the wallet again, so never retry blindly ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cancel the shipment with [`cancelShipments`](/api/v1/ops/cancelShipments/) before
    it is Out for Pickup.

    **Cancellation and refunds:** With `status: "reassign"`, the charge applied to the previous AWB is
    credited to your wallet at once and the charge for the new AWB is debited; the passbook shows the
    credit as "Awb Re-Assigned to …; Freight Charges Reversed" ([Cancellation and
    refunds](/guides/order-lifecycle/#cancellation-and-refunds)).

    This API can be used to assign the AWB (Air Waybill Number) to your shipment. The AWB is a unique
    number that helps you track the shipment and get details about it.

    Args:
        body (AssignAwbBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AssignAwbBody,

) -> Response[AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422]:
    """ Generate AWB for Shipment

     **What it does:** Assigns a courier and an AWB to a shipment.

    **When to use it:** Use it after the order is created, with its `shipment_id`; to choose the
    courier, get a `courier_id` from [`checkServiceability`](/api/v1/ops/checkServiceability/). Read the
    shipment with [`getShipment`](/api/v1/ops/getShipment/) first and do not call it when `awb` is
    already set. To see what each courier will cost before you are charged, quote first with
    `checkServiceability` ([Quote before you buy](/guides/order-lifecycle/#quote-before-you-buy)).

    **Cost and side effects:** Books the courier and charges the shipment's freight to your wallet. A
    minimum wallet balance is needed: below it, no AWB is assigned and the `200` response carries
    `status_code: 350` ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). A second
    assignment charges the wallet again, so never retry blindly ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cancel the shipment with [`cancelShipments`](/api/v1/ops/cancelShipments/) before
    it is Out for Pickup.

    **Cancellation and refunds:** With `status: "reassign"`, the charge applied to the previous AWB is
    credited to your wallet at once and the charge for the new AWB is debited; the passbook shows the
    credit as "Awb Re-Assigned to …; Freight Charges Reversed" ([Cancellation and
    refunds](/guides/order-lifecycle/#cancellation-and-refunds)).

    This API can be used to assign the AWB (Air Waybill Number) to your shipment. The AWB is a unique
    number that helps you track the shipment and get details about it.

    Args:
        body (AssignAwbBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422]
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
    body: AssignAwbBody,

) -> AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422 | None:
    """ Generate AWB for Shipment

     **What it does:** Assigns a courier and an AWB to a shipment.

    **When to use it:** Use it after the order is created, with its `shipment_id`; to choose the
    courier, get a `courier_id` from [`checkServiceability`](/api/v1/ops/checkServiceability/). Read the
    shipment with [`getShipment`](/api/v1/ops/getShipment/) first and do not call it when `awb` is
    already set. To see what each courier will cost before you are charged, quote first with
    `checkServiceability` ([Quote before you buy](/guides/order-lifecycle/#quote-before-you-buy)).

    **Cost and side effects:** Books the courier and charges the shipment's freight to your wallet. A
    minimum wallet balance is needed: below it, no AWB is assigned and the `200` response carries
    `status_code: 350` ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). A second
    assignment charges the wallet again, so never retry blindly ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cancel the shipment with [`cancelShipments`](/api/v1/ops/cancelShipments/) before
    it is Out for Pickup.

    **Cancellation and refunds:** With `status: "reassign"`, the charge applied to the previous AWB is
    credited to your wallet at once and the charge for the new AWB is debited; the passbook shows the
    credit as "Awb Re-Assigned to …; Freight Charges Reversed" ([Cancellation and
    refunds](/guides/order-lifecycle/#cancellation-and-refunds)).

    This API can be used to assign the AWB (Air Waybill Number) to your shipment. The AWB is a unique
    number that helps you track the shipment and get details about it.

    Args:
        body (AssignAwbBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssignAwbResponse200 | Error | ErrorAssignAwb400 | ErrorAssignAwb404 | ErrorAssignAwb422
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
