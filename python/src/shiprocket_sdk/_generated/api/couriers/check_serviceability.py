from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.check_serviceability_mode import check_check_serviceability_mode
from ...models.check_serviceability_mode import CheckServiceabilityMode
from ...models.check_serviceability_only_local import check_check_serviceability_only_local
from ...models.check_serviceability_only_local import CheckServiceabilityOnlyLocal
from ...models.check_serviceability_qc_check import check_check_serviceability_qc_check
from ...models.check_serviceability_qc_check import CheckServiceabilityQcCheck
from ...models.check_serviceability_response_200 import CheckServiceabilityResponse200
from ...models.error import Error
from ...models.error_check_serviceability_422 import ErrorCheckServiceability422
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    pickup_postcode: int,
    delivery_postcode: int,
    weight: float | Unset = UNSET,
    cod: bool | Unset = UNSET,
    order_id: int | Unset = UNSET,
    declared_value: float | Unset = UNSET,
    plan_id: int | Unset = UNSET,
    courier_id: int | Unset = UNSET,
    mode: CheckServiceabilityMode | Unset = UNSET,
    restricted_couriers: list[int] | Unset = UNSET,
    only_local: CheckServiceabilityOnlyLocal | Unset = UNSET,
    is_return: int | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    is_new_hyperlocal: bool | Unset = UNSET,
    lat_to: float | Unset = UNSET,
    long_to: float | Unset = UNSET,
    lat_from: float | Unset = UNSET,
    long_from: float | Unset = UNSET,
    cash: bool | Unset = UNSET,
    length: float | Unset = UNSET,
    breadth: float | Unset = UNSET,
    height: float | Unset = UNSET,
    is_document: int | Unset = UNSET,
    qc_check: CheckServiceabilityQcCheck | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["pickup_postcode"] = pickup_postcode

    params["delivery_postcode"] = delivery_postcode

    params["weight"] = weight

    params["cod"] = cod

    params["order_id"] = order_id

    params["declared_value"] = declared_value

    params["plan_id"] = plan_id

    params["courier_id"] = courier_id

    json_mode: str | Unset = UNSET
    if not isinstance(mode, Unset):
        json_mode = mode

    params["mode"] = json_mode

    json_restricted_couriers: list[int] | Unset = UNSET
    if not isinstance(restricted_couriers, Unset):
        json_restricted_couriers = restricted_couriers


    params["restricted_couriers"] = json_restricted_couriers

    json_only_local: int | Unset = UNSET
    if not isinstance(only_local, Unset):
        json_only_local = only_local

    params["only_local"] = json_only_local

    params["is_return"] = is_return

    params["shipping_method"] = shipping_method

    params["is_new_hyperlocal"] = is_new_hyperlocal

    params["lat_to"] = lat_to

    params["long_to"] = long_to

    params["lat_from"] = lat_from

    params["long_from"] = long_from

    params["cash"] = cash

    params["length"] = length

    params["breadth"] = breadth

    params["height"] = height

    params["is_document"] = is_document

    json_qc_check: int | Unset = UNSET
    if not isinstance(qc_check, Unset):
        json_qc_check = qc_check

    params["qc_check"] = json_qc_check


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/courier/serviceability/",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422 | None:
    if response.status_code == 200:
        response_200 = CheckServiceabilityResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = ErrorCheckServiceability422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    pickup_postcode: int,
    delivery_postcode: int,
    weight: float | Unset = UNSET,
    cod: bool | Unset = UNSET,
    order_id: int | Unset = UNSET,
    declared_value: float | Unset = UNSET,
    plan_id: int | Unset = UNSET,
    courier_id: int | Unset = UNSET,
    mode: CheckServiceabilityMode | Unset = UNSET,
    restricted_couriers: list[int] | Unset = UNSET,
    only_local: CheckServiceabilityOnlyLocal | Unset = UNSET,
    is_return: int | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    is_new_hyperlocal: bool | Unset = UNSET,
    lat_to: float | Unset = UNSET,
    long_to: float | Unset = UNSET,
    lat_from: float | Unset = UNSET,
    long_from: float | Unset = UNSET,
    cash: bool | Unset = UNSET,
    length: float | Unset = UNSET,
    breadth: float | Unset = UNSET,
    height: float | Unset = UNSET,
    is_document: int | Unset = UNSET,
    qc_check: CheckServiceabilityQcCheck | Unset = UNSET,

) -> Response[Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422]:
    """ Check Courier Serviceability

     Use this API to check the availability of couriers between the pickup and delivery postal codes.
    Further details like the estimated time of delivery, the rates along with the ids are also shown.

    **Note:**

    - One of either the 'order_id' or 'cod' and 'weight' is required. If you specify the order id, the
    cod and weight fields are not required and vice versa.
    - You can add further fields to add the shipment details and filter the search.

    Args:
        pickup_postcode (int):
        delivery_postcode (int):
        weight (float | Unset):
        cod (bool | Unset):
        order_id (int | Unset):
        declared_value (float | Unset):
        plan_id (int | Unset):
        courier_id (int | Unset):
        mode (CheckServiceabilityMode | Unset):
        restricted_couriers (list[int] | Unset):
        only_local (CheckServiceabilityOnlyLocal | Unset):
        is_return (int | Unset):
        shipping_method (str | Unset):
        is_new_hyperlocal (bool | Unset):
        lat_to (float | Unset):
        long_to (float | Unset):
        lat_from (float | Unset):
        long_from (float | Unset):
        cash (bool | Unset):
        length (float | Unset):
        breadth (float | Unset):
        height (float | Unset):
        is_document (int | Unset):
        qc_check (CheckServiceabilityQcCheck | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422]
     """


    kwargs = _get_kwargs(
        pickup_postcode=pickup_postcode,
delivery_postcode=delivery_postcode,
weight=weight,
cod=cod,
order_id=order_id,
declared_value=declared_value,
plan_id=plan_id,
courier_id=courier_id,
mode=mode,
restricted_couriers=restricted_couriers,
only_local=only_local,
is_return=is_return,
shipping_method=shipping_method,
is_new_hyperlocal=is_new_hyperlocal,
lat_to=lat_to,
long_to=long_to,
lat_from=lat_from,
long_from=long_from,
cash=cash,
length=length,
breadth=breadth,
height=height,
is_document=is_document,
qc_check=qc_check,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    pickup_postcode: int,
    delivery_postcode: int,
    weight: float | Unset = UNSET,
    cod: bool | Unset = UNSET,
    order_id: int | Unset = UNSET,
    declared_value: float | Unset = UNSET,
    plan_id: int | Unset = UNSET,
    courier_id: int | Unset = UNSET,
    mode: CheckServiceabilityMode | Unset = UNSET,
    restricted_couriers: list[int] | Unset = UNSET,
    only_local: CheckServiceabilityOnlyLocal | Unset = UNSET,
    is_return: int | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    is_new_hyperlocal: bool | Unset = UNSET,
    lat_to: float | Unset = UNSET,
    long_to: float | Unset = UNSET,
    lat_from: float | Unset = UNSET,
    long_from: float | Unset = UNSET,
    cash: bool | Unset = UNSET,
    length: float | Unset = UNSET,
    breadth: float | Unset = UNSET,
    height: float | Unset = UNSET,
    is_document: int | Unset = UNSET,
    qc_check: CheckServiceabilityQcCheck | Unset = UNSET,

) -> Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422 | None:
    """ Check Courier Serviceability

     Use this API to check the availability of couriers between the pickup and delivery postal codes.
    Further details like the estimated time of delivery, the rates along with the ids are also shown.

    **Note:**

    - One of either the 'order_id' or 'cod' and 'weight' is required. If you specify the order id, the
    cod and weight fields are not required and vice versa.
    - You can add further fields to add the shipment details and filter the search.

    Args:
        pickup_postcode (int):
        delivery_postcode (int):
        weight (float | Unset):
        cod (bool | Unset):
        order_id (int | Unset):
        declared_value (float | Unset):
        plan_id (int | Unset):
        courier_id (int | Unset):
        mode (CheckServiceabilityMode | Unset):
        restricted_couriers (list[int] | Unset):
        only_local (CheckServiceabilityOnlyLocal | Unset):
        is_return (int | Unset):
        shipping_method (str | Unset):
        is_new_hyperlocal (bool | Unset):
        lat_to (float | Unset):
        long_to (float | Unset):
        lat_from (float | Unset):
        long_from (float | Unset):
        cash (bool | Unset):
        length (float | Unset):
        breadth (float | Unset):
        height (float | Unset):
        is_document (int | Unset):
        qc_check (CheckServiceabilityQcCheck | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422
     """


    return sync_detailed(
        client=client,
pickup_postcode=pickup_postcode,
delivery_postcode=delivery_postcode,
weight=weight,
cod=cod,
order_id=order_id,
declared_value=declared_value,
plan_id=plan_id,
courier_id=courier_id,
mode=mode,
restricted_couriers=restricted_couriers,
only_local=only_local,
is_return=is_return,
shipping_method=shipping_method,
is_new_hyperlocal=is_new_hyperlocal,
lat_to=lat_to,
long_to=long_to,
lat_from=lat_from,
long_from=long_from,
cash=cash,
length=length,
breadth=breadth,
height=height,
is_document=is_document,
qc_check=qc_check,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    pickup_postcode: int,
    delivery_postcode: int,
    weight: float | Unset = UNSET,
    cod: bool | Unset = UNSET,
    order_id: int | Unset = UNSET,
    declared_value: float | Unset = UNSET,
    plan_id: int | Unset = UNSET,
    courier_id: int | Unset = UNSET,
    mode: CheckServiceabilityMode | Unset = UNSET,
    restricted_couriers: list[int] | Unset = UNSET,
    only_local: CheckServiceabilityOnlyLocal | Unset = UNSET,
    is_return: int | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    is_new_hyperlocal: bool | Unset = UNSET,
    lat_to: float | Unset = UNSET,
    long_to: float | Unset = UNSET,
    lat_from: float | Unset = UNSET,
    long_from: float | Unset = UNSET,
    cash: bool | Unset = UNSET,
    length: float | Unset = UNSET,
    breadth: float | Unset = UNSET,
    height: float | Unset = UNSET,
    is_document: int | Unset = UNSET,
    qc_check: CheckServiceabilityQcCheck | Unset = UNSET,

) -> Response[Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422]:
    """ Check Courier Serviceability

     Use this API to check the availability of couriers between the pickup and delivery postal codes.
    Further details like the estimated time of delivery, the rates along with the ids are also shown.

    **Note:**

    - One of either the 'order_id' or 'cod' and 'weight' is required. If you specify the order id, the
    cod and weight fields are not required and vice versa.
    - You can add further fields to add the shipment details and filter the search.

    Args:
        pickup_postcode (int):
        delivery_postcode (int):
        weight (float | Unset):
        cod (bool | Unset):
        order_id (int | Unset):
        declared_value (float | Unset):
        plan_id (int | Unset):
        courier_id (int | Unset):
        mode (CheckServiceabilityMode | Unset):
        restricted_couriers (list[int] | Unset):
        only_local (CheckServiceabilityOnlyLocal | Unset):
        is_return (int | Unset):
        shipping_method (str | Unset):
        is_new_hyperlocal (bool | Unset):
        lat_to (float | Unset):
        long_to (float | Unset):
        lat_from (float | Unset):
        long_from (float | Unset):
        cash (bool | Unset):
        length (float | Unset):
        breadth (float | Unset):
        height (float | Unset):
        is_document (int | Unset):
        qc_check (CheckServiceabilityQcCheck | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422]
     """


    kwargs = _get_kwargs(
        pickup_postcode=pickup_postcode,
delivery_postcode=delivery_postcode,
weight=weight,
cod=cod,
order_id=order_id,
declared_value=declared_value,
plan_id=plan_id,
courier_id=courier_id,
mode=mode,
restricted_couriers=restricted_couriers,
only_local=only_local,
is_return=is_return,
shipping_method=shipping_method,
is_new_hyperlocal=is_new_hyperlocal,
lat_to=lat_to,
long_to=long_to,
lat_from=lat_from,
long_from=long_from,
cash=cash,
length=length,
breadth=breadth,
height=height,
is_document=is_document,
qc_check=qc_check,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    pickup_postcode: int,
    delivery_postcode: int,
    weight: float | Unset = UNSET,
    cod: bool | Unset = UNSET,
    order_id: int | Unset = UNSET,
    declared_value: float | Unset = UNSET,
    plan_id: int | Unset = UNSET,
    courier_id: int | Unset = UNSET,
    mode: CheckServiceabilityMode | Unset = UNSET,
    restricted_couriers: list[int] | Unset = UNSET,
    only_local: CheckServiceabilityOnlyLocal | Unset = UNSET,
    is_return: int | Unset = UNSET,
    shipping_method: str | Unset = UNSET,
    is_new_hyperlocal: bool | Unset = UNSET,
    lat_to: float | Unset = UNSET,
    long_to: float | Unset = UNSET,
    lat_from: float | Unset = UNSET,
    long_from: float | Unset = UNSET,
    cash: bool | Unset = UNSET,
    length: float | Unset = UNSET,
    breadth: float | Unset = UNSET,
    height: float | Unset = UNSET,
    is_document: int | Unset = UNSET,
    qc_check: CheckServiceabilityQcCheck | Unset = UNSET,

) -> Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422 | None:
    """ Check Courier Serviceability

     Use this API to check the availability of couriers between the pickup and delivery postal codes.
    Further details like the estimated time of delivery, the rates along with the ids are also shown.

    **Note:**

    - One of either the 'order_id' or 'cod' and 'weight' is required. If you specify the order id, the
    cod and weight fields are not required and vice versa.
    - You can add further fields to add the shipment details and filter the search.

    Args:
        pickup_postcode (int):
        delivery_postcode (int):
        weight (float | Unset):
        cod (bool | Unset):
        order_id (int | Unset):
        declared_value (float | Unset):
        plan_id (int | Unset):
        courier_id (int | Unset):
        mode (CheckServiceabilityMode | Unset):
        restricted_couriers (list[int] | Unset):
        only_local (CheckServiceabilityOnlyLocal | Unset):
        is_return (int | Unset):
        shipping_method (str | Unset):
        is_new_hyperlocal (bool | Unset):
        lat_to (float | Unset):
        long_to (float | Unset):
        lat_from (float | Unset):
        long_from (float | Unset):
        cash (bool | Unset):
        length (float | Unset):
        breadth (float | Unset):
        height (float | Unset):
        is_document (int | Unset):
        qc_check (CheckServiceabilityQcCheck | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CheckServiceabilityResponse200 | Error | ErrorCheckServiceability422
     """


    return (await asyncio_detailed(
        client=client,
pickup_postcode=pickup_postcode,
delivery_postcode=delivery_postcode,
weight=weight,
cod=cod,
order_id=order_id,
declared_value=declared_value,
plan_id=plan_id,
courier_id=courier_id,
mode=mode,
restricted_couriers=restricted_couriers,
only_local=only_local,
is_return=is_return,
shipping_method=shipping_method,
is_new_hyperlocal=is_new_hyperlocal,
lat_to=lat_to,
long_to=long_to,
lat_from=lat_from,
long_from=long_from,
cash=cash,
length=length,
breadth=breadth,
height=height,
is_document=is_document,
qc_check=qc_check,

    )).parsed
