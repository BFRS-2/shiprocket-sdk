from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.check_international_serviceability_cod import check_check_international_serviceability_cod
from ...models.check_international_serviceability_cod import CheckInternationalServiceabilityCod
from ...models.check_international_serviceability_recommended_val import check_check_international_serviceability_recommended_val
from ...models.check_international_serviceability_recommended_val import CheckInternationalServiceabilityRecommendedVal
from ...models.check_international_serviceability_response_200 import CheckInternationalServiceabilityResponse200
from ...models.error import Error
from ...models.error_minimal import ErrorMinimal
from ...models.error_validation import ErrorValidation
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    order_id: int | Unset = UNSET,
    pickup_postcode: int | Unset = UNSET,
    delivery_country: str,
    weight: float,
    cod: CheckInternationalServiceabilityCod,
    length: float | Unset = 10.0,
    breadth: float | Unset = 5.0,
    height: float | Unset = 5.0,
    delivery_postcode: str | Unset = UNSET,
    currency: str | Unset = 'INR',
    purpose_of_shipment: int | Unset = 2,
    hsn_codes: str | Unset = UNSET,
    order_values: str | Unset = UNSET,
    recommended_val: CheckInternationalServiceabilityRecommendedVal | Unset = UNSET,
    is_return: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["order_id"] = order_id

    params["pickup_postcode"] = pickup_postcode

    params["delivery_country"] = delivery_country

    params["weight"] = weight

    json_cod: int = cod
    params["cod"] = json_cod

    params["length"] = length

    params["breadth"] = breadth

    params["height"] = height

    params["delivery_postcode"] = delivery_postcode

    params["currency"] = currency

    params["purpose_of_shipment"] = purpose_of_shipment

    params["hsn_codes"] = hsn_codes

    params["order_values"] = order_values

    json_recommended_val: int | Unset = UNSET
    if not isinstance(recommended_val, Unset):
        json_recommended_val = recommended_val

    params["recommended_val"] = json_recommended_val

    params["is_return"] = is_return


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/international/courier/serviceability",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation | None:
    if response.status_code == 200:
        response_200 = CheckInternationalServiceabilityResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ErrorMinimal.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    order_id: int | Unset = UNSET,
    pickup_postcode: int | Unset = UNSET,
    delivery_country: str,
    weight: float,
    cod: CheckInternationalServiceabilityCod,
    length: float | Unset = 10.0,
    breadth: float | Unset = 5.0,
    height: float | Unset = 5.0,
    delivery_postcode: str | Unset = UNSET,
    currency: str | Unset = 'INR',
    purpose_of_shipment: int | Unset = 2,
    hsn_codes: str | Unset = UNSET,
    order_values: str | Unset = UNSET,
    recommended_val: CheckInternationalServiceabilityRecommendedVal | Unset = UNSET,
    is_return: bool | Unset = UNSET,

) -> Response[CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation]:
    """ Serviceability

     This API checks courier serviceability for international orders and displays them as a list.

    **Notes:**

    - 'cod' field must be 0 as COD is not available for international orders.

    Args:
        order_id (int | Unset):
        pickup_postcode (int | Unset):
        delivery_country (str):
        weight (float):
        cod (CheckInternationalServiceabilityCod):
        length (float | Unset):  Default: 10.0.
        breadth (float | Unset):  Default: 5.0.
        height (float | Unset):  Default: 5.0.
        delivery_postcode (str | Unset):
        currency (str | Unset):  Default: 'INR'.
        purpose_of_shipment (int | Unset):  Default: 2.
        hsn_codes (str | Unset):
        order_values (str | Unset):
        recommended_val (CheckInternationalServiceabilityRecommendedVal | Unset):
        is_return (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
pickup_postcode=pickup_postcode,
delivery_country=delivery_country,
weight=weight,
cod=cod,
length=length,
breadth=breadth,
height=height,
delivery_postcode=delivery_postcode,
currency=currency,
purpose_of_shipment=purpose_of_shipment,
hsn_codes=hsn_codes,
order_values=order_values,
recommended_val=recommended_val,
is_return=is_return,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    order_id: int | Unset = UNSET,
    pickup_postcode: int | Unset = UNSET,
    delivery_country: str,
    weight: float,
    cod: CheckInternationalServiceabilityCod,
    length: float | Unset = 10.0,
    breadth: float | Unset = 5.0,
    height: float | Unset = 5.0,
    delivery_postcode: str | Unset = UNSET,
    currency: str | Unset = 'INR',
    purpose_of_shipment: int | Unset = 2,
    hsn_codes: str | Unset = UNSET,
    order_values: str | Unset = UNSET,
    recommended_val: CheckInternationalServiceabilityRecommendedVal | Unset = UNSET,
    is_return: bool | Unset = UNSET,

) -> CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation | None:
    """ Serviceability

     This API checks courier serviceability for international orders and displays them as a list.

    **Notes:**

    - 'cod' field must be 0 as COD is not available for international orders.

    Args:
        order_id (int | Unset):
        pickup_postcode (int | Unset):
        delivery_country (str):
        weight (float):
        cod (CheckInternationalServiceabilityCod):
        length (float | Unset):  Default: 10.0.
        breadth (float | Unset):  Default: 5.0.
        height (float | Unset):  Default: 5.0.
        delivery_postcode (str | Unset):
        currency (str | Unset):  Default: 'INR'.
        purpose_of_shipment (int | Unset):  Default: 2.
        hsn_codes (str | Unset):
        order_values (str | Unset):
        recommended_val (CheckInternationalServiceabilityRecommendedVal | Unset):
        is_return (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation
     """


    return sync_detailed(
        client=client,
order_id=order_id,
pickup_postcode=pickup_postcode,
delivery_country=delivery_country,
weight=weight,
cod=cod,
length=length,
breadth=breadth,
height=height,
delivery_postcode=delivery_postcode,
currency=currency,
purpose_of_shipment=purpose_of_shipment,
hsn_codes=hsn_codes,
order_values=order_values,
recommended_val=recommended_val,
is_return=is_return,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    order_id: int | Unset = UNSET,
    pickup_postcode: int | Unset = UNSET,
    delivery_country: str,
    weight: float,
    cod: CheckInternationalServiceabilityCod,
    length: float | Unset = 10.0,
    breadth: float | Unset = 5.0,
    height: float | Unset = 5.0,
    delivery_postcode: str | Unset = UNSET,
    currency: str | Unset = 'INR',
    purpose_of_shipment: int | Unset = 2,
    hsn_codes: str | Unset = UNSET,
    order_values: str | Unset = UNSET,
    recommended_val: CheckInternationalServiceabilityRecommendedVal | Unset = UNSET,
    is_return: bool | Unset = UNSET,

) -> Response[CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation]:
    """ Serviceability

     This API checks courier serviceability for international orders and displays them as a list.

    **Notes:**

    - 'cod' field must be 0 as COD is not available for international orders.

    Args:
        order_id (int | Unset):
        pickup_postcode (int | Unset):
        delivery_country (str):
        weight (float):
        cod (CheckInternationalServiceabilityCod):
        length (float | Unset):  Default: 10.0.
        breadth (float | Unset):  Default: 5.0.
        height (float | Unset):  Default: 5.0.
        delivery_postcode (str | Unset):
        currency (str | Unset):  Default: 'INR'.
        purpose_of_shipment (int | Unset):  Default: 2.
        hsn_codes (str | Unset):
        order_values (str | Unset):
        recommended_val (CheckInternationalServiceabilityRecommendedVal | Unset):
        is_return (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation]
     """


    kwargs = _get_kwargs(
        order_id=order_id,
pickup_postcode=pickup_postcode,
delivery_country=delivery_country,
weight=weight,
cod=cod,
length=length,
breadth=breadth,
height=height,
delivery_postcode=delivery_postcode,
currency=currency,
purpose_of_shipment=purpose_of_shipment,
hsn_codes=hsn_codes,
order_values=order_values,
recommended_val=recommended_val,
is_return=is_return,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    order_id: int | Unset = UNSET,
    pickup_postcode: int | Unset = UNSET,
    delivery_country: str,
    weight: float,
    cod: CheckInternationalServiceabilityCod,
    length: float | Unset = 10.0,
    breadth: float | Unset = 5.0,
    height: float | Unset = 5.0,
    delivery_postcode: str | Unset = UNSET,
    currency: str | Unset = 'INR',
    purpose_of_shipment: int | Unset = 2,
    hsn_codes: str | Unset = UNSET,
    order_values: str | Unset = UNSET,
    recommended_val: CheckInternationalServiceabilityRecommendedVal | Unset = UNSET,
    is_return: bool | Unset = UNSET,

) -> CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation | None:
    """ Serviceability

     This API checks courier serviceability for international orders and displays them as a list.

    **Notes:**

    - 'cod' field must be 0 as COD is not available for international orders.

    Args:
        order_id (int | Unset):
        pickup_postcode (int | Unset):
        delivery_country (str):
        weight (float):
        cod (CheckInternationalServiceabilityCod):
        length (float | Unset):  Default: 10.0.
        breadth (float | Unset):  Default: 5.0.
        height (float | Unset):  Default: 5.0.
        delivery_postcode (str | Unset):
        currency (str | Unset):  Default: 'INR'.
        purpose_of_shipment (int | Unset):  Default: 2.
        hsn_codes (str | Unset):
        order_values (str | Unset):
        recommended_val (CheckInternationalServiceabilityRecommendedVal | Unset):
        is_return (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckInternationalServiceabilityResponse200 | Error | ErrorMinimal | ErrorValidation
     """


    return (await asyncio_detailed(
        client=client,
order_id=order_id,
pickup_postcode=pickup_postcode,
delivery_country=delivery_country,
weight=weight,
cod=cod,
length=length,
breadth=breadth,
height=height,
delivery_postcode=delivery_postcode,
currency=currency,
purpose_of_shipment=purpose_of_shipment,
hsn_codes=hsn_codes,
order_values=order_values,
recommended_val=recommended_val,
is_return=is_return,

    )).parsed
