from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.cancel_orders_body import CancelOrdersBody
from ...models.cancel_orders_response_200 import CancelOrdersResponse200
from ...models.error import Error
from ...models.error_cancel_orders_400 import ErrorCancelOrders400
from ...models.error_cancel_orders_404 import ErrorCancelOrders404
from ...models.error_cancel_orders_422 import ErrorCancelOrders422
from ...models.error_minimal import ErrorMinimal
from typing import cast



def _get_kwargs(
    *,
    body: CancelOrdersBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/cancel",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal | None:
    if response.status_code == 200:
        response_200 = CancelOrdersResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = ErrorCancelOrders400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ErrorCancelOrders404.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = ErrorCancelOrders422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = ErrorMinimal.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CancelOrdersBody,

) -> Response[Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal]:
    """ Cancel an Order

     **What it does:** Cancels one or more orders by Shiprocket order id.

    **When to use it:** Use it when an order will not ship. If you are not sure it went through, check
    the order with [`getOrder`](/api/v1/ops/getOrder/).

    **Cost and side effects:** Cancels the order. After the AWB is assigned it also asks the courier to
    cancel the shipment, and the order shows Cancellation Requested until the courier confirms. No
    wallet charge. An order that is already cancelled is acknowledged again with `is_duplicate_request:
    1` ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API. A cancelled order stays on your account, and its
    `order_id` cannot be used for a new order.

    **Cancellation and refunds:** Before an AWB is assigned nothing has been charged, so nothing is
    credited. After the AWB is assigned and before pickup, the charge applied to the AWB is credited to
    your wallet once the cancellation is final; the response states that the amount "will be added back
    automatically to your wallet in 3-4 working days subject to confirmation from the courier". Once the
    shipment is picked up the call answers `400` (`Cannot cancel order when shipment status is …`) and
    the order cannot be cancelled ([Cancellation and refunds](/guides/order-lifecycle/#cancellation-and-
    refunds)).

    Use this API to cancel a created order. Multiple order_ids can be passed together as an array to
    cancel them simultaneously; one id is cancelled at once, several are cancelled in the background, at
    most the first 500 per call.

    Args:
        body (CancelOrdersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal]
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
    body: CancelOrdersBody,

) -> Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal | None:
    """ Cancel an Order

     **What it does:** Cancels one or more orders by Shiprocket order id.

    **When to use it:** Use it when an order will not ship. If you are not sure it went through, check
    the order with [`getOrder`](/api/v1/ops/getOrder/).

    **Cost and side effects:** Cancels the order. After the AWB is assigned it also asks the courier to
    cancel the shipment, and the order shows Cancellation Requested until the courier confirms. No
    wallet charge. An order that is already cancelled is acknowledged again with `is_duplicate_request:
    1` ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API. A cancelled order stays on your account, and its
    `order_id` cannot be used for a new order.

    **Cancellation and refunds:** Before an AWB is assigned nothing has been charged, so nothing is
    credited. After the AWB is assigned and before pickup, the charge applied to the AWB is credited to
    your wallet once the cancellation is final; the response states that the amount "will be added back
    automatically to your wallet in 3-4 working days subject to confirmation from the courier". Once the
    shipment is picked up the call answers `400` (`Cannot cancel order when shipment status is …`) and
    the order cannot be cancelled ([Cancellation and refunds](/guides/order-lifecycle/#cancellation-and-
    refunds)).

    Use this API to cancel a created order. Multiple order_ids can be passed together as an array to
    cancel them simultaneously; one id is cancelled at once, several are cancelled in the background, at
    most the first 500 per call.

    Args:
        body (CancelOrdersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CancelOrdersBody,

) -> Response[Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal]:
    """ Cancel an Order

     **What it does:** Cancels one or more orders by Shiprocket order id.

    **When to use it:** Use it when an order will not ship. If you are not sure it went through, check
    the order with [`getOrder`](/api/v1/ops/getOrder/).

    **Cost and side effects:** Cancels the order. After the AWB is assigned it also asks the courier to
    cancel the shipment, and the order shows Cancellation Requested until the courier confirms. No
    wallet charge. An order that is already cancelled is acknowledged again with `is_duplicate_request:
    1` ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API. A cancelled order stays on your account, and its
    `order_id` cannot be used for a new order.

    **Cancellation and refunds:** Before an AWB is assigned nothing has been charged, so nothing is
    credited. After the AWB is assigned and before pickup, the charge applied to the AWB is credited to
    your wallet once the cancellation is final; the response states that the amount "will be added back
    automatically to your wallet in 3-4 working days subject to confirmation from the courier". Once the
    shipment is picked up the call answers `400` (`Cannot cancel order when shipment status is …`) and
    the order cannot be cancelled ([Cancellation and refunds](/guides/order-lifecycle/#cancellation-and-
    refunds)).

    Use this API to cancel a created order. Multiple order_ids can be passed together as an array to
    cancel them simultaneously; one id is cancelled at once, several are cancelled in the background, at
    most the first 500 per call.

    Args:
        body (CancelOrdersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal]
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
    body: CancelOrdersBody,

) -> Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal | None:
    """ Cancel an Order

     **What it does:** Cancels one or more orders by Shiprocket order id.

    **When to use it:** Use it when an order will not ship. If you are not sure it went through, check
    the order with [`getOrder`](/api/v1/ops/getOrder/).

    **Cost and side effects:** Cancels the order. After the AWB is assigned it also asks the courier to
    cancel the shipment, and the order shows Cancellation Requested until the courier confirms. No
    wallet charge. An order that is already cancelled is acknowledged again with `is_duplicate_request:
    1` ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API. A cancelled order stays on your account, and its
    `order_id` cannot be used for a new order.

    **Cancellation and refunds:** Before an AWB is assigned nothing has been charged, so nothing is
    credited. After the AWB is assigned and before pickup, the charge applied to the AWB is credited to
    your wallet once the cancellation is final; the response states that the amount "will be added back
    automatically to your wallet in 3-4 working days subject to confirmation from the courier". Once the
    shipment is picked up the call answers `400` (`Cannot cancel order when shipment status is …`) and
    the order cannot be cancelled ([Cancellation and refunds](/guides/order-lifecycle/#cancellation-and-
    refunds)).

    Use this API to cancel a created order. Multiple order_ids can be passed together as an array to
    cancel them simultaneously; one id is cancelled at once, several are cancelled in the background, at
    most the first 500 per call.

    Args:
        body (CancelOrdersBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CancelOrdersResponse200 | Error | ErrorCancelOrders400 | ErrorCancelOrders404 | ErrorCancelOrders422 | ErrorMinimal
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
