from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_list_couriers_503 import ErrorListCouriers503
from ...models.list_couriers_response_200 import ListCouriersResponse200
from ...models.list_couriers_type import check_list_couriers_type
from ...models.list_couriers_type import ListCouriersType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    type_: ListCouriersType | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/courier/courierListWithCounts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorListCouriers503 | ListCouriersResponse200 | None:
    if response.status_code == 200:
        response_200 = ListCouriersResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 503:
        response_503 = ErrorListCouriers503.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorListCouriers503 | ListCouriersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_: ListCouriersType | Unset = UNSET,

) -> Response[Error | ErrorListCouriers503 | ListCouriersResponse200]:
    """ List of Couriers

     Use this API to check the list of couriers and the related information with Shiprocket based on the
    search criteria.
    **Note:**

    *   This API will work on a company level.
    *   You can use filters to sort your data. By default, all the couriers are shown if no filter is
    used.
    *   total_courier_count will change based on the filter used.

    Args:
        type_ (ListCouriersType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorListCouriers503 | ListCouriersResponse200]
     """


    kwargs = _get_kwargs(
        type_=type_,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    type_: ListCouriersType | Unset = UNSET,

) -> Error | ErrorListCouriers503 | ListCouriersResponse200 | None:
    """ List of Couriers

     Use this API to check the list of couriers and the related information with Shiprocket based on the
    search criteria.
    **Note:**

    *   This API will work on a company level.
    *   You can use filters to sort your data. By default, all the couriers are shown if no filter is
    used.
    *   total_courier_count will change based on the filter used.

    Args:
        type_ (ListCouriersType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorListCouriers503 | ListCouriersResponse200
     """


    return sync_detailed(
        client=client,
type_=type_,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_: ListCouriersType | Unset = UNSET,

) -> Response[Error | ErrorListCouriers503 | ListCouriersResponse200]:
    """ List of Couriers

     Use this API to check the list of couriers and the related information with Shiprocket based on the
    search criteria.
    **Note:**

    *   This API will work on a company level.
    *   You can use filters to sort your data. By default, all the couriers are shown if no filter is
    used.
    *   total_courier_count will change based on the filter used.

    Args:
        type_ (ListCouriersType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorListCouriers503 | ListCouriersResponse200]
     """


    kwargs = _get_kwargs(
        type_=type_,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    type_: ListCouriersType | Unset = UNSET,

) -> Error | ErrorListCouriers503 | ListCouriersResponse200 | None:
    """ List of Couriers

     Use this API to check the list of couriers and the related information with Shiprocket based on the
    search criteria.
    **Note:**

    *   This API will work on a company level.
    *   You can use filters to sort your data. By default, all the couriers are shown if no filter is
    used.
    *   total_courier_count will change based on the filter used.

    Args:
        type_ (ListCouriersType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorListCouriers503 | ListCouriersResponse200
     """


    return (await asyncio_detailed(
        client=client,
type_=type_,

    )).parsed
