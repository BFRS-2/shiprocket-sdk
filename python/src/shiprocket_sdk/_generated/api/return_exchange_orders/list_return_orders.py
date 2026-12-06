from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_return_orders_qc_order import check_list_return_orders_qc_order
from ...models.list_return_orders_qc_order import ListReturnOrdersQcOrder
from ...models.list_return_orders_response_200 import ListReturnOrdersResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort_by: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    search_by_forward_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    order_status: str | Unset = UNSET,
    courier: str | Unset = UNSET,
    return_reason: str | Unset = UNSET,
    return_order_type: str | Unset = UNSET,
    qc: str | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    search: str | Unset = UNSET,
    qc_order: ListReturnOrdersQcOrder | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["page"] = page

    params["per_page"] = per_page

    params["sort_by"] = sort_by

    params["sort"] = sort

    params["channel_id"] = channel_id

    params["channel_sku"] = channel_sku

    params["search_by_forward_id"] = search_by_forward_id

    params["payment_method"] = payment_method

    params["order_status"] = order_status

    params["courier"] = courier

    params["return_reason"] = return_reason

    params["return_order_type"] = return_order_type

    params["qc"] = qc

    params["qc_status"] = qc_status

    params["search"] = search

    json_qc_order: int | Unset = UNSET
    if not isinstance(qc_order, Unset):
        json_qc_order = qc_order

    params["qcOrder"] = json_qc_order


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/orders/processing/return",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListReturnOrdersResponse200 | None:
    if response.status_code == 200:
        response_200 = ListReturnOrdersResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListReturnOrdersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort_by: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    search_by_forward_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    order_status: str | Unset = UNSET,
    courier: str | Unset = UNSET,
    return_reason: str | Unset = UNSET,
    return_order_type: str | Unset = UNSET,
    qc: str | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    search: str | Unset = UNSET,
    qc_order: ListReturnOrdersQcOrder | Unset = UNSET,

) -> Response[Error | ListReturnOrdersResponse200]:
    """ Get All Return Orders

     Using this API, you can get a list of all created return orders in your Shiprocket account, along
    with their details.

    No parameters are required to use the API. However, further parameters can be defined to sort and
    filter the data.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort_by (str | Unset):
        sort (str | Unset):
        channel_id (str | Unset):
        channel_sku (str | Unset):
        search_by_forward_id (str | Unset):
        payment_method (str | Unset):
        order_status (str | Unset):
        courier (str | Unset):
        return_reason (str | Unset):
        return_order_type (str | Unset):
        qc (str | Unset):
        qc_status (int | Unset):
        search (str | Unset):
        qc_order (ListReturnOrdersQcOrder | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListReturnOrdersResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
page=page,
per_page=per_page,
sort_by=sort_by,
sort=sort,
channel_id=channel_id,
channel_sku=channel_sku,
search_by_forward_id=search_by_forward_id,
payment_method=payment_method,
order_status=order_status,
courier=courier,
return_reason=return_reason,
return_order_type=return_order_type,
qc=qc,
qc_status=qc_status,
search=search,
qc_order=qc_order,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort_by: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    search_by_forward_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    order_status: str | Unset = UNSET,
    courier: str | Unset = UNSET,
    return_reason: str | Unset = UNSET,
    return_order_type: str | Unset = UNSET,
    qc: str | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    search: str | Unset = UNSET,
    qc_order: ListReturnOrdersQcOrder | Unset = UNSET,

) -> Error | ListReturnOrdersResponse200 | None:
    """ Get All Return Orders

     Using this API, you can get a list of all created return orders in your Shiprocket account, along
    with their details.

    No parameters are required to use the API. However, further parameters can be defined to sort and
    filter the data.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort_by (str | Unset):
        sort (str | Unset):
        channel_id (str | Unset):
        channel_sku (str | Unset):
        search_by_forward_id (str | Unset):
        payment_method (str | Unset):
        order_status (str | Unset):
        courier (str | Unset):
        return_reason (str | Unset):
        return_order_type (str | Unset):
        qc (str | Unset):
        qc_status (int | Unset):
        search (str | Unset):
        qc_order (ListReturnOrdersQcOrder | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListReturnOrdersResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
page=page,
per_page=per_page,
sort_by=sort_by,
sort=sort,
channel_id=channel_id,
channel_sku=channel_sku,
search_by_forward_id=search_by_forward_id,
payment_method=payment_method,
order_status=order_status,
courier=courier,
return_reason=return_reason,
return_order_type=return_order_type,
qc=qc,
qc_status=qc_status,
search=search,
qc_order=qc_order,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort_by: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    search_by_forward_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    order_status: str | Unset = UNSET,
    courier: str | Unset = UNSET,
    return_reason: str | Unset = UNSET,
    return_order_type: str | Unset = UNSET,
    qc: str | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    search: str | Unset = UNSET,
    qc_order: ListReturnOrdersQcOrder | Unset = UNSET,

) -> Response[Error | ListReturnOrdersResponse200]:
    """ Get All Return Orders

     Using this API, you can get a list of all created return orders in your Shiprocket account, along
    with their details.

    No parameters are required to use the API. However, further parameters can be defined to sort and
    filter the data.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort_by (str | Unset):
        sort (str | Unset):
        channel_id (str | Unset):
        channel_sku (str | Unset):
        search_by_forward_id (str | Unset):
        payment_method (str | Unset):
        order_status (str | Unset):
        courier (str | Unset):
        return_reason (str | Unset):
        return_order_type (str | Unset):
        qc (str | Unset):
        qc_status (int | Unset):
        search (str | Unset):
        qc_order (ListReturnOrdersQcOrder | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListReturnOrdersResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
page=page,
per_page=per_page,
sort_by=sort_by,
sort=sort,
channel_id=channel_id,
channel_sku=channel_sku,
search_by_forward_id=search_by_forward_id,
payment_method=payment_method,
order_status=order_status,
courier=courier,
return_reason=return_reason,
return_order_type=return_order_type,
qc=qc,
qc_status=qc_status,
search=search,
qc_order=qc_order,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 15,
    sort_by: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    channel_id: str | Unset = UNSET,
    channel_sku: str | Unset = UNSET,
    search_by_forward_id: str | Unset = UNSET,
    payment_method: str | Unset = UNSET,
    order_status: str | Unset = UNSET,
    courier: str | Unset = UNSET,
    return_reason: str | Unset = UNSET,
    return_order_type: str | Unset = UNSET,
    qc: str | Unset = UNSET,
    qc_status: int | Unset = UNSET,
    search: str | Unset = UNSET,
    qc_order: ListReturnOrdersQcOrder | Unset = UNSET,

) -> Error | ListReturnOrdersResponse200 | None:
    """ Get All Return Orders

     Using this API, you can get a list of all created return orders in your Shiprocket account, along
    with their details.

    No parameters are required to use the API. However, further parameters can be defined to sort and
    filter the data.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 15.
        sort_by (str | Unset):
        sort (str | Unset):
        channel_id (str | Unset):
        channel_sku (str | Unset):
        search_by_forward_id (str | Unset):
        payment_method (str | Unset):
        order_status (str | Unset):
        courier (str | Unset):
        return_reason (str | Unset):
        return_order_type (str | Unset):
        qc (str | Unset):
        qc_status (int | Unset):
        search (str | Unset):
        qc_order (ListReturnOrdersQcOrder | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListReturnOrdersResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
page=page,
per_page=per_page,
sort_by=sort_by,
sort=sort,
channel_id=channel_id,
channel_sku=channel_sku,
search_by_forward_id=search_by_forward_id,
payment_method=payment_method,
order_status=order_status,
courier=courier,
return_reason=return_reason,
return_order_type=return_order_type,
qc=qc,
qc_status=qc_status,
search=search,
qc_order=qc_order,

    )).parsed
