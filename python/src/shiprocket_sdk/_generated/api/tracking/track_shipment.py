from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_tracking_auth import ErrorTrackingAuth
from ...models.track_shipment_response_200 import TrackShipmentResponse200
from ...models.track_shipment_response_429 import TrackShipmentResponse429
from typing import cast



def _get_kwargs(
    shipment_id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/courier/track/shipment/{shipment_id}".format(shipment_id=quote(str(shipment_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429 | None:
    if response.status_code == 200:
        response_200 = TrackShipmentResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = ErrorTrackingAuth.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = TrackShipmentResponse429.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429]:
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

) -> Response[Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429]:
    """ Get Tracking through Shipment ID

     Get the tracking details of your shipment by entering the shipment_id of the same in the endpoint
    URL.
    No other body parameters are required to access this API.

    The response is displayed in JSON format.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/courier/track/shipment/16104408 	|

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        shipment_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429]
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

) -> Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429 | None:
    """ Get Tracking through Shipment ID

     Get the tracking details of your shipment by entering the shipment_id of the same in the endpoint
    URL.
    No other body parameters are required to access this API.

    The response is displayed in JSON format.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/courier/track/shipment/16104408 	|

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        shipment_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429
     """


    return sync_detailed(
        shipment_id=shipment_id,
client=client,

    ).parsed

async def asyncio_detailed(
    shipment_id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429]:
    """ Get Tracking through Shipment ID

     Get the tracking details of your shipment by entering the shipment_id of the same in the endpoint
    URL.
    No other body parameters are required to access this API.

    The response is displayed in JSON format.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/courier/track/shipment/16104408 	|

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        shipment_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429]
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

) -> Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429 | None:
    """ Get Tracking through Shipment ID

     Get the tracking details of your shipment by entering the shipment_id of the same in the endpoint
    URL.
    No other body parameters are required to access this API.

    The response is displayed in JSON format.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/courier/track/shipment/16104408 	|

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        shipment_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorTrackingAuth | TrackShipmentResponse200 | TrackShipmentResponse429
     """


    return (await asyncio_detailed(
        shipment_id=shipment_id,
client=client,

    )).parsed
