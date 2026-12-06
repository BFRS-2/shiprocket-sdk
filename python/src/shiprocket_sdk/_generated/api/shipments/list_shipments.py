from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_shipments_response_200 import ListShipmentsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    per_page: int | Unset = 200,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    pickup_location: str | Unset = UNSET,
    awb: str | Unset = UNSET,
    channel_id: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["sort"] = sort

    params["sort_by"] = sort_by

    params["filter"] = filter_

    params["filter_by"] = filter_by

    params["per_page"] = per_page

    params["from"] = from_

    params["to"] = to

    params["pickup_location"] = pickup_location

    params["awb"] = awb

    params["channel_id"] = channel_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shipments",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListShipmentsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListShipmentsResponse200.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListShipmentsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    per_page: int | Unset = 200,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    pickup_location: str | Unset = UNSET,
    awb: str | Unset = UNSET,
    channel_id: int | Unset = UNSET,

) -> Response[Error | ListShipmentsResponse200]:
    """ Get All Shipment Details

     Use this API to get the shipment details of all the shipments in your Shiprocket account.

    The data is displayed in the default format if no filter or sort condition is passed. You can use
    the filter and sort conditions to streamline your data.

    Args:
        sort (str | Unset):
        sort_by (str | Unset):
        filter_ (str | Unset):
        filter_by (str | Unset):
        per_page (int | Unset):  Default: 200.
        from_ (str | Unset):
        to (str | Unset):
        pickup_location (str | Unset):
        awb (str | Unset):
        channel_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListShipmentsResponse200]
     """


    kwargs = _get_kwargs(
        sort=sort,
sort_by=sort_by,
filter_=filter_,
filter_by=filter_by,
per_page=per_page,
from_=from_,
to=to,
pickup_location=pickup_location,
awb=awb,
channel_id=channel_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    per_page: int | Unset = 200,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    pickup_location: str | Unset = UNSET,
    awb: str | Unset = UNSET,
    channel_id: int | Unset = UNSET,

) -> Error | ListShipmentsResponse200 | None:
    """ Get All Shipment Details

     Use this API to get the shipment details of all the shipments in your Shiprocket account.

    The data is displayed in the default format if no filter or sort condition is passed. You can use
    the filter and sort conditions to streamline your data.

    Args:
        sort (str | Unset):
        sort_by (str | Unset):
        filter_ (str | Unset):
        filter_by (str | Unset):
        per_page (int | Unset):  Default: 200.
        from_ (str | Unset):
        to (str | Unset):
        pickup_location (str | Unset):
        awb (str | Unset):
        channel_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListShipmentsResponse200
     """


    return sync_detailed(
        client=client,
sort=sort,
sort_by=sort_by,
filter_=filter_,
filter_by=filter_by,
per_page=per_page,
from_=from_,
to=to,
pickup_location=pickup_location,
awb=awb,
channel_id=channel_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    per_page: int | Unset = 200,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    pickup_location: str | Unset = UNSET,
    awb: str | Unset = UNSET,
    channel_id: int | Unset = UNSET,

) -> Response[Error | ListShipmentsResponse200]:
    """ Get All Shipment Details

     Use this API to get the shipment details of all the shipments in your Shiprocket account.

    The data is displayed in the default format if no filter or sort condition is passed. You can use
    the filter and sort conditions to streamline your data.

    Args:
        sort (str | Unset):
        sort_by (str | Unset):
        filter_ (str | Unset):
        filter_by (str | Unset):
        per_page (int | Unset):  Default: 200.
        from_ (str | Unset):
        to (str | Unset):
        pickup_location (str | Unset):
        awb (str | Unset):
        channel_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListShipmentsResponse200]
     """


    kwargs = _get_kwargs(
        sort=sort,
sort_by=sort_by,
filter_=filter_,
filter_by=filter_by,
per_page=per_page,
from_=from_,
to=to,
pickup_location=pickup_location,
awb=awb,
channel_id=channel_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    sort: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    filter_by: str | Unset = UNSET,
    per_page: int | Unset = 200,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    pickup_location: str | Unset = UNSET,
    awb: str | Unset = UNSET,
    channel_id: int | Unset = UNSET,

) -> Error | ListShipmentsResponse200 | None:
    """ Get All Shipment Details

     Use this API to get the shipment details of all the shipments in your Shiprocket account.

    The data is displayed in the default format if no filter or sort condition is passed. You can use
    the filter and sort conditions to streamline your data.

    Args:
        sort (str | Unset):
        sort_by (str | Unset):
        filter_ (str | Unset):
        filter_by (str | Unset):
        per_page (int | Unset):  Default: 200.
        from_ (str | Unset):
        to (str | Unset):
        pickup_location (str | Unset):
        awb (str | Unset):
        channel_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListShipmentsResponse200
     """


    return (await asyncio_detailed(
        client=client,
sort=sort,
sort_by=sort_by,
filter_=filter_,
filter_by=filter_by,
per_page=per_page,
from_=from_,
to=to,
pickup_location=pickup_location,
awb=awb,
channel_id=channel_id,

    )).parsed
