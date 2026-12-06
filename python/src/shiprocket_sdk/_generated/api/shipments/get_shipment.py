from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_shipment_response_200 import GetShipmentResponse200
from typing import cast



def _get_kwargs(
    shipment_id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shipments/{shipment_id}".format(shipment_id=quote(str(shipment_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetShipmentResponse200 | None:
    if response.status_code == 200:
        response_200 = GetShipmentResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetShipmentResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shipment_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetShipmentResponse200]:
    """ Get Details of Specific Shipment

     Returns the full detail record of one shipment on your account: the order and channel it belongs to,
    the courier and AWB, the invoice number, the pickup, delivery and return dates, the label and
    manifest links, and a `charges` block with the rate zone, the applied and charged weight and the
    amounts billed for the forward and RTO legs. A charge that has not been billed yet comes back as the
    string `N/A`. Pass the Shiprocket `shipment_id` — the value `GET /shipments` and the order APIs
    return, not your own order number. A shipment id that does not exist, or belongs to another account,
    answers with an empty body, so treat an empty response as “not found”.

    Args:
        shipment_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetShipmentResponse200]
     """


    kwargs = _get_kwargs(
        shipment_id=shipment_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    shipment_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetShipmentResponse200 | None:
    """ Get Details of Specific Shipment

     Returns the full detail record of one shipment on your account: the order and channel it belongs to,
    the courier and AWB, the invoice number, the pickup, delivery and return dates, the label and
    manifest links, and a `charges` block with the rate zone, the applied and charged weight and the
    amounts billed for the forward and RTO legs. A charge that has not been billed yet comes back as the
    string `N/A`. Pass the Shiprocket `shipment_id` — the value `GET /shipments` and the order APIs
    return, not your own order number. A shipment id that does not exist, or belongs to another account,
    answers with an empty body, so treat an empty response as “not found”.

    Args:
        shipment_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetShipmentResponse200
     """


    return sync_detailed(
        shipment_id=shipment_id,
client=client,

    ).parsed

async def asyncio_detailed(
    shipment_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | GetShipmentResponse200]:
    """ Get Details of Specific Shipment

     Returns the full detail record of one shipment on your account: the order and channel it belongs to,
    the courier and AWB, the invoice number, the pickup, delivery and return dates, the label and
    manifest links, and a `charges` block with the rate zone, the applied and charged weight and the
    amounts billed for the forward and RTO legs. A charge that has not been billed yet comes back as the
    string `N/A`. Pass the Shiprocket `shipment_id` — the value `GET /shipments` and the order APIs
    return, not your own order number. A shipment id that does not exist, or belongs to another account,
    answers with an empty body, so treat an empty response as “not found”.

    Args:
        shipment_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetShipmentResponse200]
     """


    kwargs = _get_kwargs(
        shipment_id=shipment_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    shipment_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Error | GetShipmentResponse200 | None:
    """ Get Details of Specific Shipment

     Returns the full detail record of one shipment on your account: the order and channel it belongs to,
    the courier and AWB, the invoice number, the pickup, delivery and return dates, the label and
    manifest links, and a `charges` block with the rate zone, the applied and charged weight and the
    amounts billed for the forward and RTO legs. A charge that has not been billed yet comes back as the
    string `N/A`. Pass the Shiprocket `shipment_id` — the value `GET /shipments` and the order APIs
    return, not your own order number. A shipment id that does not exist, or belongs to another account,
    answers with an empty body, so treat an empty response as “not found”.

    Args:
        shipment_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetShipmentResponse200
     """


    return (await asyncio_detailed(
        shipment_id=shipment_id,
client=client,

    )).parsed
