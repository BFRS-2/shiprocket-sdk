from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_list_orders_422 import ErrorListOrders422
from ...models.list_orders_date_type import check_list_orders_date_type
from ...models.list_orders_date_type import ListOrdersDateType
from ...models.list_orders_fbs_all_orders import check_list_orders_fbs_all_orders
from ...models.list_orders_fbs_all_orders import ListOrdersFbsAllOrders
from ...models.list_orders_filter_by import check_list_orders_filter_by
from ...models.list_orders_filter_by import ListOrdersFilterBy
from ...models.list_orders_is_order_verified import check_list_orders_is_order_verified
from ...models.list_orders_is_order_verified import ListOrdersIsOrderVerified
from ...models.list_orders_response_200 import ListOrdersResponse200
from ...models.list_orders_sort import check_list_orders_sort
from ...models.list_orders_sort import ListOrdersSort
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: ListOrdersFilterBy | Unset = UNSET,
    sort: ListOrdersSort | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    status: int | Unset = UNSET,
    warehouse_code: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    product_name: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    is_international: int | Unset = UNSET,
    sla_breached: str | Unset = UNSET,
    qc: int | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    is_duplicate: int | Unset = UNSET,
    is_hold: int | Unset = UNSET,
    onhold: int | Unset = UNSET,
    show_cancelled_requests: int | Unset = UNSET,
    marketplace_order: str | Unset = UNSET,
    d2c_order: str | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    srf_failed_reason: str | Unset = UNSET,
    is_order_verified: ListOrdersIsOrderVerified | Unset = UNSET,
    previously_cancelled: str | Unset = UNSET,
    ship_weight: str | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    secured_shipments: str | Unset = UNSET,
    is_promise_request: int | Unset = UNSET,
    refund_method: str | Unset = UNSET,
    rts_v2: int | Unset = 0,
    sub_tab: str | Unset = UNSET,
    fbs: int | Unset = UNSET,
    get_count: int | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    date_type: ListOrdersDateType | Unset = UNSET,
    fbs_all_orders: ListOrdersFbsAllOrders | Unset = UNSET,
    pickup_location: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["per_page"] = per_page

    params["search"] = search

    params["search_customer_info"] = search_customer_info

    params["from"] = from_

    params["to"] = to

    params["updated_from"] = updated_from

    params["updated_to"] = updated_to

    params["filter"] = filter_

    json_filter_by: str | Unset = UNSET
    if not isinstance(filter_by, Unset):
        json_filter_by = filter_by

    params["filter_by"] = json_filter_by

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["sort_by"] = sort_by

    params["status"] = status

    params["warehouse_code"] = warehouse_code

    params["channel_sku"] = channel_sku

    params["product_name"] = product_name

    params["courier_id"] = courier_id

    params["channel_id"] = channel_id

    params["is_international"] = is_international

    params["sla_breached"] = sla_breached

    params["qc"] = qc

    params["qc_status"] = qc_status

    params["is_duplicate"] = is_duplicate

    params["is_hold"] = is_hold

    params["onhold"] = onhold

    params["show_cancelled_requests"] = show_cancelled_requests

    params["marketplace_order"] = marketplace_order

    params["d2c_order"] = d2c_order

    params["shipping_method"] = shipping_method

    params["srf_failed_reason"] = srf_failed_reason

    json_is_order_verified: int | Unset = UNSET
    if not isinstance(is_order_verified, Unset):
        json_is_order_verified = is_order_verified

    params["is_order_verified"] = json_is_order_verified

    params["previously_cancelled"] = previously_cancelled

    params["ship_weight"] = ship_weight

    params["forward_order_type"] = forward_order_type

    params["secured_shipments"] = secured_shipments

    params["is_promise_request"] = is_promise_request

    params["refund_method"] = refund_method

    params["rts_v2"] = rts_v2

    params["sub_tab"] = sub_tab

    params["fbs"] = fbs

    params["get_count"] = get_count

    params["pickup_address_id"] = pickup_address_id

    params["payment_method"] = payment_method

    json_date_type: str | Unset = UNSET
    if not isinstance(date_type, Unset):
        json_date_type = date_type

    params["date_type"] = json_date_type

    json_fbs_all_orders: int | Unset = UNSET
    if not isinstance(fbs_all_orders, Unset):
        json_fbs_all_orders = fbs_all_orders

    params["fbs_all_orders"] = json_fbs_all_orders

    params["pickup_location"] = pickup_location


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/orders",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorListOrders422 | ListOrdersResponse200 | None:
    if response.status_code == 200:
        response_200 = ListOrdersResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 422:
        response_422 = ErrorListOrders422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorListOrders422 | ListOrdersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: ListOrdersFilterBy | Unset = UNSET,
    sort: ListOrdersSort | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    status: int | Unset = UNSET,
    warehouse_code: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    product_name: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    is_international: int | Unset = UNSET,
    sla_breached: str | Unset = UNSET,
    qc: int | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    is_duplicate: int | Unset = UNSET,
    is_hold: int | Unset = UNSET,
    onhold: int | Unset = UNSET,
    show_cancelled_requests: int | Unset = UNSET,
    marketplace_order: str | Unset = UNSET,
    d2c_order: str | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    srf_failed_reason: str | Unset = UNSET,
    is_order_verified: ListOrdersIsOrderVerified | Unset = UNSET,
    previously_cancelled: str | Unset = UNSET,
    ship_weight: str | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    secured_shipments: str | Unset = UNSET,
    is_promise_request: int | Unset = UNSET,
    refund_method: str | Unset = UNSET,
    rts_v2: int | Unset = 0,
    sub_tab: str | Unset = UNSET,
    fbs: int | Unset = UNSET,
    get_count: int | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    date_type: ListOrdersDateType | Unset = UNSET,
    fbs_all_orders: ListOrdersFbsAllOrders | Unset = UNSET,
    pickup_location: str | Unset = UNSET,

) -> Response[Error | ErrorListOrders422 | ListOrdersResponse200]:
    """ Get All Orders

     This API call will display a list of all created and available orders in your Shiprocket account.
    The product and shipment details are displayed as sub-arrays within each order detail.

    You can also sort and filter the data according to your needs by passing the optional parameters.
    Not passing anything will display the data in the default format.

    You can also fetch the data based on the order update date. PFB the validations:

    ```
    1. if updated_to => passed and updated_from not passed =>, error will come => Please send
    update_from date along with update_to date
    2. if updated_from => passed and updated_to => paased => and from-to > 30 then error => Difference
    between updated_from and update_to date should not be greater than 30 days.
    3. if updated_From < 30 then error => Updated_from date should not be less than 30 days from current
    date

     ```

    Args:
        page (int | Unset):
        per_page (int | Unset):
        search (str | Unset):
        search_customer_info (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        filter_ (str | Unset):
        filter_by (ListOrdersFilterBy | Unset):
        sort (ListOrdersSort | Unset):
        sort_by (str | Unset):
        status (int | Unset):
        warehouse_code (str | Unset):
        channel_sku (str | Unset):
        product_name (str | Unset):
        courier_id (str | Unset):
        channel_id (str | Unset):
        is_international (int | Unset):
        sla_breached (str | Unset):
        qc (int | Unset):
        qc_status (int | Unset):
        is_duplicate (int | Unset):
        is_hold (int | Unset):
        onhold (int | Unset):
        show_cancelled_requests (int | Unset):
        marketplace_order (str | Unset):
        d2c_order (str | Unset):
        shipping_method (str | Unset):
        srf_failed_reason (str | Unset):
        is_order_verified (ListOrdersIsOrderVerified | Unset):
        previously_cancelled (str | Unset):
        ship_weight (str | Unset):
        forward_order_type (str | Unset):
        secured_shipments (str | Unset):
        is_promise_request (int | Unset):
        refund_method (str | Unset):
        rts_v2 (int | Unset):  Default: 0.
        sub_tab (str | Unset):
        fbs (int | Unset):
        get_count (int | Unset):
        pickup_address_id (str | Unset):
        payment_method (str | Unset):
        date_type (ListOrdersDateType | Unset):
        fbs_all_orders (ListOrdersFbsAllOrders | Unset):
        pickup_location (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorListOrders422 | ListOrdersResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
search=search,
search_customer_info=search_customer_info,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
filter_=filter_,
filter_by=filter_by,
sort=sort,
sort_by=sort_by,
status=status,
warehouse_code=warehouse_code,
channel_sku=channel_sku,
product_name=product_name,
courier_id=courier_id,
channel_id=channel_id,
is_international=is_international,
sla_breached=sla_breached,
qc=qc,
qc_status=qc_status,
is_duplicate=is_duplicate,
is_hold=is_hold,
onhold=onhold,
show_cancelled_requests=show_cancelled_requests,
marketplace_order=marketplace_order,
d2c_order=d2c_order,
shipping_method=shipping_method,
srf_failed_reason=srf_failed_reason,
is_order_verified=is_order_verified,
previously_cancelled=previously_cancelled,
ship_weight=ship_weight,
forward_order_type=forward_order_type,
secured_shipments=secured_shipments,
is_promise_request=is_promise_request,
refund_method=refund_method,
rts_v2=rts_v2,
sub_tab=sub_tab,
fbs=fbs,
get_count=get_count,
pickup_address_id=pickup_address_id,
payment_method=payment_method,
date_type=date_type,
fbs_all_orders=fbs_all_orders,
pickup_location=pickup_location,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: ListOrdersFilterBy | Unset = UNSET,
    sort: ListOrdersSort | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    status: int | Unset = UNSET,
    warehouse_code: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    product_name: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    is_international: int | Unset = UNSET,
    sla_breached: str | Unset = UNSET,
    qc: int | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    is_duplicate: int | Unset = UNSET,
    is_hold: int | Unset = UNSET,
    onhold: int | Unset = UNSET,
    show_cancelled_requests: int | Unset = UNSET,
    marketplace_order: str | Unset = UNSET,
    d2c_order: str | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    srf_failed_reason: str | Unset = UNSET,
    is_order_verified: ListOrdersIsOrderVerified | Unset = UNSET,
    previously_cancelled: str | Unset = UNSET,
    ship_weight: str | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    secured_shipments: str | Unset = UNSET,
    is_promise_request: int | Unset = UNSET,
    refund_method: str | Unset = UNSET,
    rts_v2: int | Unset = 0,
    sub_tab: str | Unset = UNSET,
    fbs: int | Unset = UNSET,
    get_count: int | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    date_type: ListOrdersDateType | Unset = UNSET,
    fbs_all_orders: ListOrdersFbsAllOrders | Unset = UNSET,
    pickup_location: str | Unset = UNSET,

) -> Error | ErrorListOrders422 | ListOrdersResponse200 | None:
    """ Get All Orders

     This API call will display a list of all created and available orders in your Shiprocket account.
    The product and shipment details are displayed as sub-arrays within each order detail.

    You can also sort and filter the data according to your needs by passing the optional parameters.
    Not passing anything will display the data in the default format.

    You can also fetch the data based on the order update date. PFB the validations:

    ```
    1. if updated_to => passed and updated_from not passed =>, error will come => Please send
    update_from date along with update_to date
    2. if updated_from => passed and updated_to => paased => and from-to > 30 then error => Difference
    between updated_from and update_to date should not be greater than 30 days.
    3. if updated_From < 30 then error => Updated_from date should not be less than 30 days from current
    date

     ```

    Args:
        page (int | Unset):
        per_page (int | Unset):
        search (str | Unset):
        search_customer_info (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        filter_ (str | Unset):
        filter_by (ListOrdersFilterBy | Unset):
        sort (ListOrdersSort | Unset):
        sort_by (str | Unset):
        status (int | Unset):
        warehouse_code (str | Unset):
        channel_sku (str | Unset):
        product_name (str | Unset):
        courier_id (str | Unset):
        channel_id (str | Unset):
        is_international (int | Unset):
        sla_breached (str | Unset):
        qc (int | Unset):
        qc_status (int | Unset):
        is_duplicate (int | Unset):
        is_hold (int | Unset):
        onhold (int | Unset):
        show_cancelled_requests (int | Unset):
        marketplace_order (str | Unset):
        d2c_order (str | Unset):
        shipping_method (str | Unset):
        srf_failed_reason (str | Unset):
        is_order_verified (ListOrdersIsOrderVerified | Unset):
        previously_cancelled (str | Unset):
        ship_weight (str | Unset):
        forward_order_type (str | Unset):
        secured_shipments (str | Unset):
        is_promise_request (int | Unset):
        refund_method (str | Unset):
        rts_v2 (int | Unset):  Default: 0.
        sub_tab (str | Unset):
        fbs (int | Unset):
        get_count (int | Unset):
        pickup_address_id (str | Unset):
        payment_method (str | Unset):
        date_type (ListOrdersDateType | Unset):
        fbs_all_orders (ListOrdersFbsAllOrders | Unset):
        pickup_location (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorListOrders422 | ListOrdersResponse200
     """


    return sync_detailed(
        client=client,
page=page,
per_page=per_page,
search=search,
search_customer_info=search_customer_info,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
filter_=filter_,
filter_by=filter_by,
sort=sort,
sort_by=sort_by,
status=status,
warehouse_code=warehouse_code,
channel_sku=channel_sku,
product_name=product_name,
courier_id=courier_id,
channel_id=channel_id,
is_international=is_international,
sla_breached=sla_breached,
qc=qc,
qc_status=qc_status,
is_duplicate=is_duplicate,
is_hold=is_hold,
onhold=onhold,
show_cancelled_requests=show_cancelled_requests,
marketplace_order=marketplace_order,
d2c_order=d2c_order,
shipping_method=shipping_method,
srf_failed_reason=srf_failed_reason,
is_order_verified=is_order_verified,
previously_cancelled=previously_cancelled,
ship_weight=ship_weight,
forward_order_type=forward_order_type,
secured_shipments=secured_shipments,
is_promise_request=is_promise_request,
refund_method=refund_method,
rts_v2=rts_v2,
sub_tab=sub_tab,
fbs=fbs,
get_count=get_count,
pickup_address_id=pickup_address_id,
payment_method=payment_method,
date_type=date_type,
fbs_all_orders=fbs_all_orders,
pickup_location=pickup_location,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: ListOrdersFilterBy | Unset = UNSET,
    sort: ListOrdersSort | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    status: int | Unset = UNSET,
    warehouse_code: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    product_name: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    is_international: int | Unset = UNSET,
    sla_breached: str | Unset = UNSET,
    qc: int | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    is_duplicate: int | Unset = UNSET,
    is_hold: int | Unset = UNSET,
    onhold: int | Unset = UNSET,
    show_cancelled_requests: int | Unset = UNSET,
    marketplace_order: str | Unset = UNSET,
    d2c_order: str | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    srf_failed_reason: str | Unset = UNSET,
    is_order_verified: ListOrdersIsOrderVerified | Unset = UNSET,
    previously_cancelled: str | Unset = UNSET,
    ship_weight: str | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    secured_shipments: str | Unset = UNSET,
    is_promise_request: int | Unset = UNSET,
    refund_method: str | Unset = UNSET,
    rts_v2: int | Unset = 0,
    sub_tab: str | Unset = UNSET,
    fbs: int | Unset = UNSET,
    get_count: int | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    date_type: ListOrdersDateType | Unset = UNSET,
    fbs_all_orders: ListOrdersFbsAllOrders | Unset = UNSET,
    pickup_location: str | Unset = UNSET,

) -> Response[Error | ErrorListOrders422 | ListOrdersResponse200]:
    """ Get All Orders

     This API call will display a list of all created and available orders in your Shiprocket account.
    The product and shipment details are displayed as sub-arrays within each order detail.

    You can also sort and filter the data according to your needs by passing the optional parameters.
    Not passing anything will display the data in the default format.

    You can also fetch the data based on the order update date. PFB the validations:

    ```
    1. if updated_to => passed and updated_from not passed =>, error will come => Please send
    update_from date along with update_to date
    2. if updated_from => passed and updated_to => paased => and from-to > 30 then error => Difference
    between updated_from and update_to date should not be greater than 30 days.
    3. if updated_From < 30 then error => Updated_from date should not be less than 30 days from current
    date

     ```

    Args:
        page (int | Unset):
        per_page (int | Unset):
        search (str | Unset):
        search_customer_info (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        filter_ (str | Unset):
        filter_by (ListOrdersFilterBy | Unset):
        sort (ListOrdersSort | Unset):
        sort_by (str | Unset):
        status (int | Unset):
        warehouse_code (str | Unset):
        channel_sku (str | Unset):
        product_name (str | Unset):
        courier_id (str | Unset):
        channel_id (str | Unset):
        is_international (int | Unset):
        sla_breached (str | Unset):
        qc (int | Unset):
        qc_status (int | Unset):
        is_duplicate (int | Unset):
        is_hold (int | Unset):
        onhold (int | Unset):
        show_cancelled_requests (int | Unset):
        marketplace_order (str | Unset):
        d2c_order (str | Unset):
        shipping_method (str | Unset):
        srf_failed_reason (str | Unset):
        is_order_verified (ListOrdersIsOrderVerified | Unset):
        previously_cancelled (str | Unset):
        ship_weight (str | Unset):
        forward_order_type (str | Unset):
        secured_shipments (str | Unset):
        is_promise_request (int | Unset):
        refund_method (str | Unset):
        rts_v2 (int | Unset):  Default: 0.
        sub_tab (str | Unset):
        fbs (int | Unset):
        get_count (int | Unset):
        pickup_address_id (str | Unset):
        payment_method (str | Unset):
        date_type (ListOrdersDateType | Unset):
        fbs_all_orders (ListOrdersFbsAllOrders | Unset):
        pickup_location (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorListOrders422 | ListOrdersResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
search=search,
search_customer_info=search_customer_info,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
filter_=filter_,
filter_by=filter_by,
sort=sort,
sort_by=sort_by,
status=status,
warehouse_code=warehouse_code,
channel_sku=channel_sku,
product_name=product_name,
courier_id=courier_id,
channel_id=channel_id,
is_international=is_international,
sla_breached=sla_breached,
qc=qc,
qc_status=qc_status,
is_duplicate=is_duplicate,
is_hold=is_hold,
onhold=onhold,
show_cancelled_requests=show_cancelled_requests,
marketplace_order=marketplace_order,
d2c_order=d2c_order,
shipping_method=shipping_method,
srf_failed_reason=srf_failed_reason,
is_order_verified=is_order_verified,
previously_cancelled=previously_cancelled,
ship_weight=ship_weight,
forward_order_type=forward_order_type,
secured_shipments=secured_shipments,
is_promise_request=is_promise_request,
refund_method=refund_method,
rts_v2=rts_v2,
sub_tab=sub_tab,
fbs=fbs,
get_count=get_count,
pickup_address_id=pickup_address_id,
payment_method=payment_method,
date_type=date_type,
fbs_all_orders=fbs_all_orders,
pickup_location=pickup_location,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    search: str | Unset = UNSET,
    search_customer_info: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: ListOrdersFilterBy | Unset = UNSET,
    sort: ListOrdersSort | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    status: int | Unset = UNSET,
    warehouse_code: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    product_name: str | Unset = UNSET,
    courier_id: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    is_international: int | Unset = UNSET,
    sla_breached: str | Unset = UNSET,
    qc: int | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    is_duplicate: int | Unset = UNSET,
    is_hold: int | Unset = UNSET,
    onhold: int | Unset = UNSET,
    show_cancelled_requests: int | Unset = UNSET,
    marketplace_order: str | Unset = UNSET,
    d2c_order: str | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    srf_failed_reason: str | Unset = UNSET,
    is_order_verified: ListOrdersIsOrderVerified | Unset = UNSET,
    previously_cancelled: str | Unset = UNSET,
    ship_weight: str | Unset = UNSET,
    forward_order_type: str | Unset = UNSET,
    secured_shipments: str | Unset = UNSET,
    is_promise_request: int | Unset = UNSET,
    refund_method: str | Unset = UNSET,
    rts_v2: int | Unset = 0,
    sub_tab: str | Unset = UNSET,
    fbs: int | Unset = UNSET,
    get_count: int | Unset = UNSET,
    pickup_address_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    date_type: ListOrdersDateType | Unset = UNSET,
    fbs_all_orders: ListOrdersFbsAllOrders | Unset = UNSET,
    pickup_location: str | Unset = UNSET,

) -> Error | ErrorListOrders422 | ListOrdersResponse200 | None:
    """ Get All Orders

     This API call will display a list of all created and available orders in your Shiprocket account.
    The product and shipment details are displayed as sub-arrays within each order detail.

    You can also sort and filter the data according to your needs by passing the optional parameters.
    Not passing anything will display the data in the default format.

    You can also fetch the data based on the order update date. PFB the validations:

    ```
    1. if updated_to => passed and updated_from not passed =>, error will come => Please send
    update_from date along with update_to date
    2. if updated_from => passed and updated_to => paased => and from-to > 30 then error => Difference
    between updated_from and update_to date should not be greater than 30 days.
    3. if updated_From < 30 then error => Updated_from date should not be less than 30 days from current
    date

     ```

    Args:
        page (int | Unset):
        per_page (int | Unset):
        search (str | Unset):
        search_customer_info (str | Unset):
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        filter_ (str | Unset):
        filter_by (ListOrdersFilterBy | Unset):
        sort (ListOrdersSort | Unset):
        sort_by (str | Unset):
        status (int | Unset):
        warehouse_code (str | Unset):
        channel_sku (str | Unset):
        product_name (str | Unset):
        courier_id (str | Unset):
        channel_id (str | Unset):
        is_international (int | Unset):
        sla_breached (str | Unset):
        qc (int | Unset):
        qc_status (int | Unset):
        is_duplicate (int | Unset):
        is_hold (int | Unset):
        onhold (int | Unset):
        show_cancelled_requests (int | Unset):
        marketplace_order (str | Unset):
        d2c_order (str | Unset):
        shipping_method (str | Unset):
        srf_failed_reason (str | Unset):
        is_order_verified (ListOrdersIsOrderVerified | Unset):
        previously_cancelled (str | Unset):
        ship_weight (str | Unset):
        forward_order_type (str | Unset):
        secured_shipments (str | Unset):
        is_promise_request (int | Unset):
        refund_method (str | Unset):
        rts_v2 (int | Unset):  Default: 0.
        sub_tab (str | Unset):
        fbs (int | Unset):
        get_count (int | Unset):
        pickup_address_id (str | Unset):
        payment_method (str | Unset):
        date_type (ListOrdersDateType | Unset):
        fbs_all_orders (ListOrdersFbsAllOrders | Unset):
        pickup_location (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorListOrders422 | ListOrdersResponse200
     """


    return (await asyncio_detailed(
        client=client,
page=page,
per_page=per_page,
search=search,
search_customer_info=search_customer_info,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
filter_=filter_,
filter_by=filter_by,
sort=sort,
sort_by=sort_by,
status=status,
warehouse_code=warehouse_code,
channel_sku=channel_sku,
product_name=product_name,
courier_id=courier_id,
channel_id=channel_id,
is_international=is_international,
sla_breached=sla_breached,
qc=qc,
qc_status=qc_status,
is_duplicate=is_duplicate,
is_hold=is_hold,
onhold=onhold,
show_cancelled_requests=show_cancelled_requests,
marketplace_order=marketplace_order,
d2c_order=d2c_order,
shipping_method=shipping_method,
srf_failed_reason=srf_failed_reason,
is_order_verified=is_order_verified,
previously_cancelled=previously_cancelled,
ship_weight=ship_weight,
forward_order_type=forward_order_type,
secured_shipments=secured_shipments,
is_promise_request=is_promise_request,
refund_method=refund_method,
rts_v2=rts_v2,
sub_tab=sub_tab,
fbs=fbs,
get_count=get_count,
pickup_address_id=pickup_address_id,
payment_method=payment_method,
date_type=date_type,
fbs_all_orders=fbs_all_orders,
pickup_location=pickup_location,

    )).parsed
