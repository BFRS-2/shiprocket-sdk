from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_validation import ErrorValidation
from ...models.track_international_orders_response_200 import TrackInternationalOrdersResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    get_count: int | Unset = UNSET,
    is_international: int | Unset = UNSET,
    etd_breached: int | Unset = UNSET,
    secured_shipments: int | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    delivery_delayed: int | Unset = UNSET,
    delivery_delay_reason: str | Unset = UNSET,
    sub_status: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    payment_filter: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["per_page"] = per_page

    params["sort"] = sort

    params["sort_by"] = sort_by

    params["from"] = from_

    params["to"] = to

    params["filter_by"] = filter_by

    params["filter"] = filter_

    params["search"] = search

    params["search_customer_info"] = search_customer_info

    params["get_count"] = get_count

    params["is_international"] = is_international

    params["etd_breached"] = etd_breached

    params["secured_shipments"] = secured_shipments

    params["forward_order_type"] = forward_order_type

    params["delivery_delayed"] = delivery_delayed

    params["delivery_delay_reason"] = delivery_delay_reason

    params["sub_status"] = sub_status

    params["courier_id"] = courier_id

    params["pickup_address_id"] = pickup_address_id

    params["channel_filter"] = channel_filter

    params["status_filter"] = status_filter

    params["payment_filter"] = payment_filter


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/international/orders/track",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorValidation | TrackInternationalOrdersResponse200 | None:
    if response.status_code == 200:
        response_200 = TrackInternationalOrdersResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorValidation | TrackInternationalOrdersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    get_count: int | Unset = UNSET,
    is_international: int | Unset = UNSET,
    etd_breached: int | Unset = UNSET,
    secured_shipments: int | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    delivery_delayed: int | Unset = UNSET,
    delivery_delay_reason: str | Unset = UNSET,
    sub_status: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    payment_filter: str | Unset = UNSET,

) -> Response[Error | ErrorValidation | TrackInternationalOrdersResponse200]:
    """ Tracking

     Get the tracking details of your shipments. No other body parameters are required to access this
    API.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort (str | Unset):
        sort_by (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        filter_by (str | Unset):
        filter_ (str | Unset):
        search (str | Unset):
        search_customer_info (str | Unset):
        get_count (int | Unset):
        is_international (int | Unset):
        etd_breached (int | Unset):
        secured_shipments (int | Unset):
        forward_order_type (str | Unset):
        delivery_delayed (int | Unset):
        delivery_delay_reason (str | Unset):
        sub_status (str | Unset):
        courier_id (str | Unset):
        pickup_address_id (str | Unset):
        channel_filter (str | Unset):
        status_filter (str | Unset):
        payment_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorValidation | TrackInternationalOrdersResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,
from_=from_,
to=to,
filter_by=filter_by,
filter_=filter_,
search=search,
search_customer_info=search_customer_info,
get_count=get_count,
is_international=is_international,
etd_breached=etd_breached,
secured_shipments=secured_shipments,
forward_order_type=forward_order_type,
delivery_delayed=delivery_delayed,
delivery_delay_reason=delivery_delay_reason,
sub_status=sub_status,
courier_id=courier_id,
pickup_address_id=pickup_address_id,
channel_filter=channel_filter,
status_filter=status_filter,
payment_filter=payment_filter,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    get_count: int | Unset = UNSET,
    is_international: int | Unset = UNSET,
    etd_breached: int | Unset = UNSET,
    secured_shipments: int | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    delivery_delayed: int | Unset = UNSET,
    delivery_delay_reason: str | Unset = UNSET,
    sub_status: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    payment_filter: str | Unset = UNSET,

) -> Error | ErrorValidation | TrackInternationalOrdersResponse200 | None:
    """ Tracking

     Get the tracking details of your shipments. No other body parameters are required to access this
    API.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort (str | Unset):
        sort_by (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        filter_by (str | Unset):
        filter_ (str | Unset):
        search (str | Unset):
        search_customer_info (str | Unset):
        get_count (int | Unset):
        is_international (int | Unset):
        etd_breached (int | Unset):
        secured_shipments (int | Unset):
        forward_order_type (str | Unset):
        delivery_delayed (int | Unset):
        delivery_delay_reason (str | Unset):
        sub_status (str | Unset):
        courier_id (str | Unset):
        pickup_address_id (str | Unset):
        channel_filter (str | Unset):
        status_filter (str | Unset):
        payment_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorValidation | TrackInternationalOrdersResponse200
     """


    return sync_detailed(
        client=client,
page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,
from_=from_,
to=to,
filter_by=filter_by,
filter_=filter_,
search=search,
search_customer_info=search_customer_info,
get_count=get_count,
is_international=is_international,
etd_breached=etd_breached,
secured_shipments=secured_shipments,
forward_order_type=forward_order_type,
delivery_delayed=delivery_delayed,
delivery_delay_reason=delivery_delay_reason,
sub_status=sub_status,
courier_id=courier_id,
pickup_address_id=pickup_address_id,
channel_filter=channel_filter,
status_filter=status_filter,
payment_filter=payment_filter,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    get_count: int | Unset = UNSET,
    is_international: int | Unset = UNSET,
    etd_breached: int | Unset = UNSET,
    secured_shipments: int | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    delivery_delayed: int | Unset = UNSET,
    delivery_delay_reason: str | Unset = UNSET,
    sub_status: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    payment_filter: str | Unset = UNSET,

) -> Response[Error | ErrorValidation | TrackInternationalOrdersResponse200]:
    """ Tracking

     Get the tracking details of your shipments. No other body parameters are required to access this
    API.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort (str | Unset):
        sort_by (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        filter_by (str | Unset):
        filter_ (str | Unset):
        search (str | Unset):
        search_customer_info (str | Unset):
        get_count (int | Unset):
        is_international (int | Unset):
        etd_breached (int | Unset):
        secured_shipments (int | Unset):
        forward_order_type (str | Unset):
        delivery_delayed (int | Unset):
        delivery_delay_reason (str | Unset):
        sub_status (str | Unset):
        courier_id (str | Unset):
        pickup_address_id (str | Unset):
        channel_filter (str | Unset):
        status_filter (str | Unset):
        payment_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorValidation | TrackInternationalOrdersResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,
from_=from_,
to=to,
filter_by=filter_by,
filter_=filter_,
search=search,
search_customer_info=search_customer_info,
get_count=get_count,
is_international=is_international,
etd_breached=etd_breached,
secured_shipments=secured_shipments,
forward_order_type=forward_order_type,
delivery_delayed=delivery_delayed,
delivery_delay_reason=delivery_delay_reason,
sub_status=sub_status,
courier_id=courier_id,
pickup_address_id=pickup_address_id,
channel_filter=channel_filter,
status_filter=status_filter,
payment_filter=payment_filter,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    get_count: int | Unset = UNSET,
    is_international: int | Unset = UNSET,
    etd_breached: int | Unset = UNSET,
    secured_shipments: int | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    delivery_delayed: int | Unset = UNSET,
    delivery_delay_reason: str | Unset = UNSET,
    sub_status: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    channel_filter: str | Unset = UNSET,
    status_filter: str | Unset = UNSET,
    payment_filter: str | Unset = UNSET,

) -> Error | ErrorValidation | TrackInternationalOrdersResponse200 | None:
    """ Tracking

     Get the tracking details of your shipments. No other body parameters are required to access this
    API.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort (str | Unset):
        sort_by (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        filter_by (str | Unset):
        filter_ (str | Unset):
        search (str | Unset):
        search_customer_info (str | Unset):
        get_count (int | Unset):
        is_international (int | Unset):
        etd_breached (int | Unset):
        secured_shipments (int | Unset):
        forward_order_type (str | Unset):
        delivery_delayed (int | Unset):
        delivery_delay_reason (str | Unset):
        sub_status (str | Unset):
        courier_id (str | Unset):
        pickup_address_id (str | Unset):
        channel_filter (str | Unset):
        status_filter (str | Unset):
        payment_filter (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorValidation | TrackInternationalOrdersResponse200
     """


    return (await asyncio_detailed(
        client=client,
page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,
from_=from_,
to=to,
filter_by=filter_by,
filter_=filter_,
search=search,
search_customer_info=search_customer_info,
get_count=get_count,
is_international=is_international,
etd_breached=etd_breached,
secured_shipments=secured_shipments,
forward_order_type=forward_order_type,
delivery_delayed=delivery_delayed,
delivery_delay_reason=delivery_delay_reason,
sub_status=sub_status,
courier_id=courier_id,
pickup_address_id=pickup_address_id,
channel_filter=channel_filter,
status_filter=status_filter,
payment_filter=payment_filter,

    )).parsed
