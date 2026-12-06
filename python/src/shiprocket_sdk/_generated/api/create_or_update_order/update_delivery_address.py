from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_validation_minimal import ErrorValidationMinimal
from ...models.update_delivery_address_body import UpdateDeliveryAddressBody
from typing import cast



def _get_kwargs(
    *,
    body: UpdateDeliveryAddressBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/address/update",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | ErrorValidationMinimal | None:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error | ErrorValidationMinimal]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDeliveryAddressBody,

) -> Response[Any | Error | ErrorValidationMinimal]:
    """ Update Customer Delivery Address

     **What it does:** Updates the buyer's name and delivery address on an existing order.

    **When to use it:** Use it to correct a delivery address before pickup. Read the order with
    [`getOrder`](/api/v1/ops/getOrder/) first: its status decides which fields are accepted.

    **Cost and side effects:** Changes the order and, when it has one, its shipment. No wallet charge;
    the AWB and courier stay as they are.

    **How to undo:** Send the request again with the previous values.

    You can update the customer's name and delivery address through this API by passing the Shiprocket
    order id and the necessary customer details.

    **How the request is checked depends on the order status.**

    | Order status | Checks | Result |
    |---|---|---|
    | NEW, INVOICED, UNMAPPED, UNFULFILLABLE, PICKUP BOOKED | every field below (name, phone, address,
    city, state, country, pincode, email, alternate phone) | `422` when a field fails, else `202` |
    | READY TO SHIP, PICKUP QUEUE, PICKUP ERROR (AWB assigned, not yet picked up) | only
    `shipping_address` (3 to 80 characters) and `shipping_address_2` (max 80); the request may carry
    only `order_id`, `shipping_address`, `shipping_address_2`, `shipping_latitude` and
    `shipping_longitude` | `422` for a bad address line, `400` for any other key, else `202` |
    | any other status (pickup scheduled, shipped, cancelled, ...) | the field checks of the first row
    run first | `422` for a failing field, else `400` "Cannot perform action, as order is already in ...
    status" |

    **202 means the change is saved.** The update is applied before the response is sent, not queued;
    the body is empty. Fields you leave out keep their current values. On an order with a shipment, the
    shipment's delivery address and customer details are updated too. Read the result back with `GET
    /orders/show/{id}`.

    **After AWB assignment** (READY TO SHIP, PICKUP QUEUE, PICKUP ERROR) the address can still be
    changed until pickup: the AWB and courier stay as they are, the new address is written to the order
    and the shipment, and no courier or serviceability re-check is made. Some accounts are exempt from
    the key restriction in the second row; for them every field is accepted in these statuses and saved
    with only the address-line checks (for example a missing phone keeps the old phone, and a 5-digit
    phone or a pincode such as `1` is stored as sent).

    After the field checks a few more checks answer `400`: Address 1 and Address 2 together over 190
    characters, a phone made of one repeated digit (for example `11` or `9999999999`), a COD order moved
    outside India, an empty country, a missing state for countries that need one, a zero-value
    international prepaid order, and a name or address that is not UTF-8 or not English.

    Args:
        body (UpdateDeliveryAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorValidationMinimal]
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
    body: UpdateDeliveryAddressBody,

) -> Any | Error | ErrorValidationMinimal | None:
    """ Update Customer Delivery Address

     **What it does:** Updates the buyer's name and delivery address on an existing order.

    **When to use it:** Use it to correct a delivery address before pickup. Read the order with
    [`getOrder`](/api/v1/ops/getOrder/) first: its status decides which fields are accepted.

    **Cost and side effects:** Changes the order and, when it has one, its shipment. No wallet charge;
    the AWB and courier stay as they are.

    **How to undo:** Send the request again with the previous values.

    You can update the customer's name and delivery address through this API by passing the Shiprocket
    order id and the necessary customer details.

    **How the request is checked depends on the order status.**

    | Order status | Checks | Result |
    |---|---|---|
    | NEW, INVOICED, UNMAPPED, UNFULFILLABLE, PICKUP BOOKED | every field below (name, phone, address,
    city, state, country, pincode, email, alternate phone) | `422` when a field fails, else `202` |
    | READY TO SHIP, PICKUP QUEUE, PICKUP ERROR (AWB assigned, not yet picked up) | only
    `shipping_address` (3 to 80 characters) and `shipping_address_2` (max 80); the request may carry
    only `order_id`, `shipping_address`, `shipping_address_2`, `shipping_latitude` and
    `shipping_longitude` | `422` for a bad address line, `400` for any other key, else `202` |
    | any other status (pickup scheduled, shipped, cancelled, ...) | the field checks of the first row
    run first | `422` for a failing field, else `400` "Cannot perform action, as order is already in ...
    status" |

    **202 means the change is saved.** The update is applied before the response is sent, not queued;
    the body is empty. Fields you leave out keep their current values. On an order with a shipment, the
    shipment's delivery address and customer details are updated too. Read the result back with `GET
    /orders/show/{id}`.

    **After AWB assignment** (READY TO SHIP, PICKUP QUEUE, PICKUP ERROR) the address can still be
    changed until pickup: the AWB and courier stay as they are, the new address is written to the order
    and the shipment, and no courier or serviceability re-check is made. Some accounts are exempt from
    the key restriction in the second row; for them every field is accepted in these statuses and saved
    with only the address-line checks (for example a missing phone keeps the old phone, and a 5-digit
    phone or a pincode such as `1` is stored as sent).

    After the field checks a few more checks answer `400`: Address 1 and Address 2 together over 190
    characters, a phone made of one repeated digit (for example `11` or `9999999999`), a COD order moved
    outside India, an empty country, a missing state for countries that need one, a zero-value
    international prepaid order, and a name or address that is not UTF-8 or not English.

    Args:
        body (UpdateDeliveryAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorValidationMinimal
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDeliveryAddressBody,

) -> Response[Any | Error | ErrorValidationMinimal]:
    """ Update Customer Delivery Address

     **What it does:** Updates the buyer's name and delivery address on an existing order.

    **When to use it:** Use it to correct a delivery address before pickup. Read the order with
    [`getOrder`](/api/v1/ops/getOrder/) first: its status decides which fields are accepted.

    **Cost and side effects:** Changes the order and, when it has one, its shipment. No wallet charge;
    the AWB and courier stay as they are.

    **How to undo:** Send the request again with the previous values.

    You can update the customer's name and delivery address through this API by passing the Shiprocket
    order id and the necessary customer details.

    **How the request is checked depends on the order status.**

    | Order status | Checks | Result |
    |---|---|---|
    | NEW, INVOICED, UNMAPPED, UNFULFILLABLE, PICKUP BOOKED | every field below (name, phone, address,
    city, state, country, pincode, email, alternate phone) | `422` when a field fails, else `202` |
    | READY TO SHIP, PICKUP QUEUE, PICKUP ERROR (AWB assigned, not yet picked up) | only
    `shipping_address` (3 to 80 characters) and `shipping_address_2` (max 80); the request may carry
    only `order_id`, `shipping_address`, `shipping_address_2`, `shipping_latitude` and
    `shipping_longitude` | `422` for a bad address line, `400` for any other key, else `202` |
    | any other status (pickup scheduled, shipped, cancelled, ...) | the field checks of the first row
    run first | `422` for a failing field, else `400` "Cannot perform action, as order is already in ...
    status" |

    **202 means the change is saved.** The update is applied before the response is sent, not queued;
    the body is empty. Fields you leave out keep their current values. On an order with a shipment, the
    shipment's delivery address and customer details are updated too. Read the result back with `GET
    /orders/show/{id}`.

    **After AWB assignment** (READY TO SHIP, PICKUP QUEUE, PICKUP ERROR) the address can still be
    changed until pickup: the AWB and courier stay as they are, the new address is written to the order
    and the shipment, and no courier or serviceability re-check is made. Some accounts are exempt from
    the key restriction in the second row; for them every field is accepted in these statuses and saved
    with only the address-line checks (for example a missing phone keeps the old phone, and a 5-digit
    phone or a pincode such as `1` is stored as sent).

    After the field checks a few more checks answer `400`: Address 1 and Address 2 together over 190
    characters, a phone made of one repeated digit (for example `11` or `9999999999`), a COD order moved
    outside India, an empty country, a missing state for countries that need one, a zero-value
    international prepaid order, and a name or address that is not UTF-8 or not English.

    Args:
        body (UpdateDeliveryAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorValidationMinimal]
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
    body: UpdateDeliveryAddressBody,

) -> Any | Error | ErrorValidationMinimal | None:
    """ Update Customer Delivery Address

     **What it does:** Updates the buyer's name and delivery address on an existing order.

    **When to use it:** Use it to correct a delivery address before pickup. Read the order with
    [`getOrder`](/api/v1/ops/getOrder/) first: its status decides which fields are accepted.

    **Cost and side effects:** Changes the order and, when it has one, its shipment. No wallet charge;
    the AWB and courier stay as they are.

    **How to undo:** Send the request again with the previous values.

    You can update the customer's name and delivery address through this API by passing the Shiprocket
    order id and the necessary customer details.

    **How the request is checked depends on the order status.**

    | Order status | Checks | Result |
    |---|---|---|
    | NEW, INVOICED, UNMAPPED, UNFULFILLABLE, PICKUP BOOKED | every field below (name, phone, address,
    city, state, country, pincode, email, alternate phone) | `422` when a field fails, else `202` |
    | READY TO SHIP, PICKUP QUEUE, PICKUP ERROR (AWB assigned, not yet picked up) | only
    `shipping_address` (3 to 80 characters) and `shipping_address_2` (max 80); the request may carry
    only `order_id`, `shipping_address`, `shipping_address_2`, `shipping_latitude` and
    `shipping_longitude` | `422` for a bad address line, `400` for any other key, else `202` |
    | any other status (pickup scheduled, shipped, cancelled, ...) | the field checks of the first row
    run first | `422` for a failing field, else `400` "Cannot perform action, as order is already in ...
    status" |

    **202 means the change is saved.** The update is applied before the response is sent, not queued;
    the body is empty. Fields you leave out keep their current values. On an order with a shipment, the
    shipment's delivery address and customer details are updated too. Read the result back with `GET
    /orders/show/{id}`.

    **After AWB assignment** (READY TO SHIP, PICKUP QUEUE, PICKUP ERROR) the address can still be
    changed until pickup: the AWB and courier stay as they are, the new address is written to the order
    and the shipment, and no courier or serviceability re-check is made. Some accounts are exempt from
    the key restriction in the second row; for them every field is accepted in these statuses and saved
    with only the address-line checks (for example a missing phone keeps the old phone, and a 5-digit
    phone or a pincode such as `1` is stored as sent).

    After the field checks a few more checks answer `400`: Address 1 and Address 2 together over 190
    characters, a phone made of one repeated digit (for example `11` or `9999999999`), a COD order moved
    outside India, an empty country, a missing state for countries that need one, a zero-value
    international prepaid order, and a name or address that is not UTF-8 or not English.

    Args:
        body (UpdateDeliveryAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorValidationMinimal
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
