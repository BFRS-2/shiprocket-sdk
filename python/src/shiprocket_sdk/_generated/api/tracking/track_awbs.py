from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_minimal import ErrorMinimal
from ...models.track_awbs_body import TrackAwbsBody
from ...models.track_awbs_response_200 import TrackAwbsResponse200
from typing import cast



def _get_kwargs(
    *,
    body: TrackAwbsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/courier/track/awbs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | ErrorMinimal | TrackAwbsResponse200 | None:
    if response.status_code == 200:
        response_200 = TrackAwbsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 500:
        response_500 = ErrorMinimal.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error | ErrorMinimal | TrackAwbsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TrackAwbsBody,

) -> Response[Any | Error | ErrorMinimal | TrackAwbsResponse200]:
    """ Get Tracking Data for Multiple AWBS

     **What it does:** Returns tracking for up to 50 AWBs in one call.

    **When to use it:** Use it to check several shipments at once; for one AWB use
    [`trackAwb`](/api/v1/ops/trackAwb/).

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    Get the tracking details of multiple shipments by entering their AWB codes together as an array.

    The response is displayed in JSON format.

    **Notes:**
    - Data must be passed as a string array.
    - Maximum of 50 AWB codes is supported at a time.

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        body (TrackAwbsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorMinimal | TrackAwbsResponse200]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: TrackAwbsBody,

) -> Any | Error | ErrorMinimal | TrackAwbsResponse200 | None:
    """ Get Tracking Data for Multiple AWBS

     **What it does:** Returns tracking for up to 50 AWBs in one call.

    **When to use it:** Use it to check several shipments at once; for one AWB use
    [`trackAwb`](/api/v1/ops/trackAwb/).

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    Get the tracking details of multiple shipments by entering their AWB codes together as an array.

    The response is displayed in JSON format.

    **Notes:**
    - Data must be passed as a string array.
    - Maximum of 50 AWB codes is supported at a time.

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        body (TrackAwbsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorMinimal | TrackAwbsResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TrackAwbsBody,

) -> Response[Any | Error | ErrorMinimal | TrackAwbsResponse200]:
    """ Get Tracking Data for Multiple AWBS

     **What it does:** Returns tracking for up to 50 AWBs in one call.

    **When to use it:** Use it to check several shipments at once; for one AWB use
    [`trackAwb`](/api/v1/ops/trackAwb/).

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    Get the tracking details of multiple shipments by entering their AWB codes together as an array.

    The response is displayed in JSON format.

    **Notes:**
    - Data must be passed as a string array.
    - Maximum of 50 AWB codes is supported at a time.

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        body (TrackAwbsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | ErrorMinimal | TrackAwbsResponse200]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TrackAwbsBody,

) -> Any | Error | ErrorMinimal | TrackAwbsResponse200 | None:
    """ Get Tracking Data for Multiple AWBS

     **What it does:** Returns tracking for up to 50 AWBs in one call.

    **When to use it:** Use it to check several shipments at once; for one AWB use
    [`trackAwb`](/api/v1/ops/trackAwb/).

    **Cost and side effects:** No wallet charge. It does not create or change orders, shipments, courier
    bookings or money.

    **How to undo:** Nothing to undo: the call changes nothing on your account.

    Get the tracking details of multiple shipments by entering their AWB codes together as an array.

    The response is displayed in JSON format.

    **Notes:**
    - Data must be passed as a string array.
    - Maximum of 50 AWB codes is supported at a time.

    Status IDs and labels: see [Tracking statuses](/guides/tracking-statuses/).

    Args:
        body (TrackAwbsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | ErrorMinimal | TrackAwbsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
