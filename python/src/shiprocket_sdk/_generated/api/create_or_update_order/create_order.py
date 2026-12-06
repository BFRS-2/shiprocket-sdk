from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_order_body import CreateOrderBody
from ...models.create_order_response_200 import CreateOrderResponse200
from ...models.error import Error
from ...models.error_create_order_400 import ErrorCreateOrder400
from ...models.error_create_order_422 import ErrorCreateOrder422
from typing import cast



def _get_kwargs(
    *,
    body: CreateOrderBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/create/adhoc",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422 | None:
    if response.status_code == 200:
        response_200 = CreateOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorCreateOrder400.from_dict(response.json())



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
        response_422 = ErrorCreateOrder422.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateOrderBody,

) -> Response[CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422]:
    """ Create Custom Order

     **What it does:** Creates a custom order on your account and returns its Shiprocket `order_id` and
    `shipment_id`.

    **When to use it:** Use it to push a new order into Shiprocket. After a timeout, look the order up
    first with [`listOrders`](/api/v1/ops/listOrders/) (`search` set to your `order_id`).

    **Cost and side effects:** Creates an order. It can also assign an AWB automatically (the response
    then carries `awb_code`), and an assigned AWB is charged to your wallet ([wallet
    costs](/guides/rate-limits-and-retries/#no-test-environment)). Sending the same `order_id` again on
    the same channel returns the existing order and creates nothing new ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). The cancelled
    order stays on your account, and its `order_id` cannot be used for a new order.

    Use this API to create a quick custom order. Quick orders are the ones where we do not store the
    product details in the master catalogue.

    You have to pass all the required params at the minimum to create a quick custom order. You can add
    additional parameters as per your preference.

    **Note:**

    - In case the 'shipping_is_billing' field is false, further shipping detail fields are required.


    If no channel id is passed, the order will be assigned to the default custom channel. If the channel
    id is not known, use the 'Get Integrated Channel Details' API to get the list of all integrated
    channels in your Shiprocket account.

    - If order_id already belongs to an order on the same channel, the API returns that existing order
    instead of creating a new one; the existing order is not changed.

    - This also applies to cancelled orders: reusing their order_id returns the cancelled order. Use a
    new order_id to create a new order.

    - Be sure to input the correct calculated sub_total amount. The total is not calculated
    automatically through the API.

    - The 'order_id' returned in the response is the Shiprocket order_id. Please save this order ID as
    we will use this in future API calls.

    Args:
        body (CreateOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422]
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
    body: CreateOrderBody,

) -> CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422 | None:
    """ Create Custom Order

     **What it does:** Creates a custom order on your account and returns its Shiprocket `order_id` and
    `shipment_id`.

    **When to use it:** Use it to push a new order into Shiprocket. After a timeout, look the order up
    first with [`listOrders`](/api/v1/ops/listOrders/) (`search` set to your `order_id`).

    **Cost and side effects:** Creates an order. It can also assign an AWB automatically (the response
    then carries `awb_code`), and an assigned AWB is charged to your wallet ([wallet
    costs](/guides/rate-limits-and-retries/#no-test-environment)). Sending the same `order_id` again on
    the same channel returns the existing order and creates nothing new ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). The cancelled
    order stays on your account, and its `order_id` cannot be used for a new order.

    Use this API to create a quick custom order. Quick orders are the ones where we do not store the
    product details in the master catalogue.

    You have to pass all the required params at the minimum to create a quick custom order. You can add
    additional parameters as per your preference.

    **Note:**

    - In case the 'shipping_is_billing' field is false, further shipping detail fields are required.


    If no channel id is passed, the order will be assigned to the default custom channel. If the channel
    id is not known, use the 'Get Integrated Channel Details' API to get the list of all integrated
    channels in your Shiprocket account.

    - If order_id already belongs to an order on the same channel, the API returns that existing order
    instead of creating a new one; the existing order is not changed.

    - This also applies to cancelled orders: reusing their order_id returns the cancelled order. Use a
    new order_id to create a new order.

    - Be sure to input the correct calculated sub_total amount. The total is not calculated
    automatically through the API.

    - The 'order_id' returned in the response is the Shiprocket order_id. Please save this order ID as
    we will use this in future API calls.

    Args:
        body (CreateOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateOrderBody,

) -> Response[CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422]:
    """ Create Custom Order

     **What it does:** Creates a custom order on your account and returns its Shiprocket `order_id` and
    `shipment_id`.

    **When to use it:** Use it to push a new order into Shiprocket. After a timeout, look the order up
    first with [`listOrders`](/api/v1/ops/listOrders/) (`search` set to your `order_id`).

    **Cost and side effects:** Creates an order. It can also assign an AWB automatically (the response
    then carries `awb_code`), and an assigned AWB is charged to your wallet ([wallet
    costs](/guides/rate-limits-and-retries/#no-test-environment)). Sending the same `order_id` again on
    the same channel returns the existing order and creates nothing new ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). The cancelled
    order stays on your account, and its `order_id` cannot be used for a new order.

    Use this API to create a quick custom order. Quick orders are the ones where we do not store the
    product details in the master catalogue.

    You have to pass all the required params at the minimum to create a quick custom order. You can add
    additional parameters as per your preference.

    **Note:**

    - In case the 'shipping_is_billing' field is false, further shipping detail fields are required.


    If no channel id is passed, the order will be assigned to the default custom channel. If the channel
    id is not known, use the 'Get Integrated Channel Details' API to get the list of all integrated
    channels in your Shiprocket account.

    - If order_id already belongs to an order on the same channel, the API returns that existing order
    instead of creating a new one; the existing order is not changed.

    - This also applies to cancelled orders: reusing their order_id returns the cancelled order. Use a
    new order_id to create a new order.

    - Be sure to input the correct calculated sub_total amount. The total is not calculated
    automatically through the API.

    - The 'order_id' returned in the response is the Shiprocket order_id. Please save this order ID as
    we will use this in future API calls.

    Args:
        body (CreateOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422]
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
    body: CreateOrderBody,

) -> CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422 | None:
    """ Create Custom Order

     **What it does:** Creates a custom order on your account and returns its Shiprocket `order_id` and
    `shipment_id`.

    **When to use it:** Use it to push a new order into Shiprocket. After a timeout, look the order up
    first with [`listOrders`](/api/v1/ops/listOrders/) (`search` set to your `order_id`).

    **Cost and side effects:** Creates an order. It can also assign an AWB automatically (the response
    then carries `awb_code`), and an assigned AWB is charged to your wallet ([wallet
    costs](/guides/rate-limits-and-retries/#no-test-environment)). Sending the same `order_id` again on
    the same channel returns the existing order and creates nothing new ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). The cancelled
    order stays on your account, and its `order_id` cannot be used for a new order.

    Use this API to create a quick custom order. Quick orders are the ones where we do not store the
    product details in the master catalogue.

    You have to pass all the required params at the minimum to create a quick custom order. You can add
    additional parameters as per your preference.

    **Note:**

    - In case the 'shipping_is_billing' field is false, further shipping detail fields are required.


    If no channel id is passed, the order will be assigned to the default custom channel. If the channel
    id is not known, use the 'Get Integrated Channel Details' API to get the list of all integrated
    channels in your Shiprocket account.

    - If order_id already belongs to an order on the same channel, the API returns that existing order
    instead of creating a new one; the existing order is not changed.

    - This also applies to cancelled orders: reusing their order_id returns the cancelled order. Use a
    new order_id to create a new order.

    - Be sure to input the correct calculated sub_total amount. The total is not calculated
    automatically through the API.

    - The 'order_id' returned in the response is the Shiprocket order_id. Please save this order ID as
    we will use this in future API calls.

    Args:
        body (CreateOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateOrderResponse200 | Error | ErrorCreateOrder400 | ErrorCreateOrder422
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
