from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_tracking_auth import ErrorTrackingAuth
from ...models.track_awb_response_200 import TrackAwbResponse200
from typing import cast



def _get_kwargs(
    awb_code: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/courier/track/awb/{awb_code}".format(awb_code=quote(str(awb_code), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | ErrorTrackingAuth | TrackAwbResponse200 | None:
    if response.status_code == 200:
        response_200 = TrackAwbResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = ErrorTrackingAuth.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error | ErrorTrackingAuth | TrackAwbResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    awb_code: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error | ErrorTrackingAuth | TrackAwbResponse200]:
    """ Get Tracking through AWB

     Get the tracking details of your shipment by entering the AWB code of the same in the endpoint URL
    itself.
    No other body parameters are required to access this API.

    The response is displayed in JSON format.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/courier/track/awb/788830567028 	|

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        awb_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorTrackingAuth | TrackAwbResponse200]
     """


    kwargs = _get_kwargs(
        awb_code=awb_code,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    awb_code: str,
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | ErrorTrackingAuth | TrackAwbResponse200 | None:
    """ Get Tracking through AWB

     Get the tracking details of your shipment by entering the AWB code of the same in the endpoint URL
    itself.
    No other body parameters are required to access this API.

    The response is displayed in JSON format.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/courier/track/awb/788830567028 	|

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        awb_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorTrackingAuth | TrackAwbResponse200
     """


    return sync_detailed(
        awb_code=awb_code,
client=client,

    ).parsed

async def asyncio_detailed(
    awb_code: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any | Error | ErrorTrackingAuth | TrackAwbResponse200]:
    """ Get Tracking through AWB

     Get the tracking details of your shipment by entering the AWB code of the same in the endpoint URL
    itself.
    No other body parameters are required to access this API.

    The response is displayed in JSON format.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/courier/track/awb/788830567028 	|

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        awb_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorTrackingAuth | TrackAwbResponse200]
     """


    kwargs = _get_kwargs(
        awb_code=awb_code,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    awb_code: str,
    *,
    client: AuthenticatedClient | Client,

) -> Any | Error | ErrorTrackingAuth | TrackAwbResponse200 | None:
    """ Get Tracking through AWB

     Get the tracking details of your shipment by entering the AWB code of the same in the endpoint URL
    itself.
    No other body parameters are required to access this API.

    The response is displayed in JSON format.

    #### Path:

    |                 **EXAMPLE**                	|
    |:------------------------------------------:	|
    | https://apiv2.shiprocket.in/v1/external/courier/track/awb/788830567028 	|

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        awb_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorTrackingAuth | TrackAwbResponse200
     """


    return (await asyncio_detailed(
        awb_code=awb_code,
client=client,

    )).parsed
