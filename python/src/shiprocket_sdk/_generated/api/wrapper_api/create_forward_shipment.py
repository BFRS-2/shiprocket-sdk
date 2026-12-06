from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_forward_shipment_body import CreateForwardShipmentBody
from ...models.create_forward_shipment_response_200 import CreateForwardShipmentResponse200
from ...models.error import Error
from ...models.error_create_forward_shipment_422 import ErrorCreateForwardShipment422
from typing import cast



def _get_kwargs(
    *,
    body: CreateForwardShipmentBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shipments/create/forward-shipment",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422 | None:
    if response.status_code == 200:
        response_200 = CreateForwardShipmentResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 422:
        response_422 = ErrorCreateForwardShipment422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateForwardShipmentBody,

) -> Response[CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422]:
    """ Forward

     **What it does:** Creates an order, assigns the courier and AWB, requests pickup and generates the
    label and manifest in one call.

    **When to use it:** Use it when you want the whole forward flow in one request. Before you send it
    again, read the order with [`listOrders`](/api/v1/ops/listOrders/) (`search` set to your `order_id`)
    and check whether `awb` is already set. To see what each courier will cost before you are charged,
    quote first with `checkServiceability` ([Quote before you buy](/guides/order-lifecycle/#quote-
    before-you-buy)).

    **Cost and side effects:** Creates an order, books the courier and charges the shipping cost to your
    wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). A second request with
    the same `order_id` within 60 seconds is rejected (`status: 0`, parallel request). After that, a
    repeat does not create a second order, but it can assign a new AWB to the existing shipment, and the
    earlier AWB is not cancelled by that call ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). Once an AWB is
    assigned, this also cancels the shipment with the courier.

    **Cancellation and refunds:** To cancel what this call created, use
    [`cancelOrders`](/api/v1/ops/cancelOrders/) or [`cancelShipments`](/api/v1/ops/cancelShipments/);
    what is credited back, and when, is described in [Cancellation and refunds](/guides/order-
    lifecycle/#cancellation-and-refunds).

    Use this API to do multiple tasks in one go, namely creating a quick order, requesting its shipment,
    and finally generating the label and the manifest for the same order.

    This API integrates several other APIs to perform all these tasks together.

    **Notes:**

    - Use the 'vendor_details' array to add a new pickup location to your account and assign it to your
    order.

    - The 'pickup_location' field must contain a new pickup location name for adding a new pickup
    location to your Shiprocket account.

    - In case of multiple items per order, please pass the final weight (sum total weight of items) of
    the shipment.

    Args:
        body (CreateForwardShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422]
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
    body: CreateForwardShipmentBody,

) -> CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422 | None:
    """ Forward

     **What it does:** Creates an order, assigns the courier and AWB, requests pickup and generates the
    label and manifest in one call.

    **When to use it:** Use it when you want the whole forward flow in one request. Before you send it
    again, read the order with [`listOrders`](/api/v1/ops/listOrders/) (`search` set to your `order_id`)
    and check whether `awb` is already set. To see what each courier will cost before you are charged,
    quote first with `checkServiceability` ([Quote before you buy](/guides/order-lifecycle/#quote-
    before-you-buy)).

    **Cost and side effects:** Creates an order, books the courier and charges the shipping cost to your
    wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). A second request with
    the same `order_id` within 60 seconds is rejected (`status: 0`, parallel request). After that, a
    repeat does not create a second order, but it can assign a new AWB to the existing shipment, and the
    earlier AWB is not cancelled by that call ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). Once an AWB is
    assigned, this also cancels the shipment with the courier.

    **Cancellation and refunds:** To cancel what this call created, use
    [`cancelOrders`](/api/v1/ops/cancelOrders/) or [`cancelShipments`](/api/v1/ops/cancelShipments/);
    what is credited back, and when, is described in [Cancellation and refunds](/guides/order-
    lifecycle/#cancellation-and-refunds).

    Use this API to do multiple tasks in one go, namely creating a quick order, requesting its shipment,
    and finally generating the label and the manifest for the same order.

    This API integrates several other APIs to perform all these tasks together.

    **Notes:**

    - Use the 'vendor_details' array to add a new pickup location to your account and assign it to your
    order.

    - The 'pickup_location' field must contain a new pickup location name for adding a new pickup
    location to your Shiprocket account.

    - In case of multiple items per order, please pass the final weight (sum total weight of items) of
    the shipment.

    Args:
        body (CreateForwardShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateForwardShipmentBody,

) -> Response[CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422]:
    """ Forward

     **What it does:** Creates an order, assigns the courier and AWB, requests pickup and generates the
    label and manifest in one call.

    **When to use it:** Use it when you want the whole forward flow in one request. Before you send it
    again, read the order with [`listOrders`](/api/v1/ops/listOrders/) (`search` set to your `order_id`)
    and check whether `awb` is already set. To see what each courier will cost before you are charged,
    quote first with `checkServiceability` ([Quote before you buy](/guides/order-lifecycle/#quote-
    before-you-buy)).

    **Cost and side effects:** Creates an order, books the courier and charges the shipping cost to your
    wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). A second request with
    the same `order_id` within 60 seconds is rejected (`status: 0`, parallel request). After that, a
    repeat does not create a second order, but it can assign a new AWB to the existing shipment, and the
    earlier AWB is not cancelled by that call ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). Once an AWB is
    assigned, this also cancels the shipment with the courier.

    **Cancellation and refunds:** To cancel what this call created, use
    [`cancelOrders`](/api/v1/ops/cancelOrders/) or [`cancelShipments`](/api/v1/ops/cancelShipments/);
    what is credited back, and when, is described in [Cancellation and refunds](/guides/order-
    lifecycle/#cancellation-and-refunds).

    Use this API to do multiple tasks in one go, namely creating a quick order, requesting its shipment,
    and finally generating the label and the manifest for the same order.

    This API integrates several other APIs to perform all these tasks together.

    **Notes:**

    - Use the 'vendor_details' array to add a new pickup location to your account and assign it to your
    order.

    - The 'pickup_location' field must contain a new pickup location name for adding a new pickup
    location to your Shiprocket account.

    - In case of multiple items per order, please pass the final weight (sum total weight of items) of
    the shipment.

    Args:
        body (CreateForwardShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422]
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
    body: CreateForwardShipmentBody,

) -> CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422 | None:
    """ Forward

     **What it does:** Creates an order, assigns the courier and AWB, requests pickup and generates the
    label and manifest in one call.

    **When to use it:** Use it when you want the whole forward flow in one request. Before you send it
    again, read the order with [`listOrders`](/api/v1/ops/listOrders/) (`search` set to your `order_id`)
    and check whether `awb` is already set. To see what each courier will cost before you are charged,
    quote first with `checkServiceability` ([Quote before you buy](/guides/order-lifecycle/#quote-
    before-you-buy)).

    **Cost and side effects:** Creates an order, books the courier and charges the shipping cost to your
    wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). A second request with
    the same `order_id` within 60 seconds is rejected (`status: 0`, parallel request). After that, a
    repeat does not create a second order, but it can assign a new AWB to the existing shipment, and the
    earlier AWB is not cancelled by that call ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). Once an AWB is
    assigned, this also cancels the shipment with the courier.

    **Cancellation and refunds:** To cancel what this call created, use
    [`cancelOrders`](/api/v1/ops/cancelOrders/) or [`cancelShipments`](/api/v1/ops/cancelShipments/);
    what is credited back, and when, is described in [Cancellation and refunds](/guides/order-
    lifecycle/#cancellation-and-refunds).

    Use this API to do multiple tasks in one go, namely creating a quick order, requesting its shipment,
    and finally generating the label and the manifest for the same order.

    This API integrates several other APIs to perform all these tasks together.

    **Notes:**

    - Use the 'vendor_details' array to add a new pickup location to your account and assign it to your
    order.

    - The 'pickup_location' field must contain a new pickup location name for adding a new pickup
    location to your Shiprocket account.

    - In case of multiple items per order, please pass the final weight (sum total weight of items) of
    the shipment.

    Args:
        body (CreateForwardShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateForwardShipmentResponse200 | Error | ErrorCreateForwardShipment422
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
