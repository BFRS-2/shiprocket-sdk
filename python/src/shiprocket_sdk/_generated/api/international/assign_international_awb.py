from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.assign_international_awb_body import AssignInternationalAwbBody
from ...models.assign_international_awb_response_200 import AssignInternationalAwbResponse200
from ...models.error import Error
from ...models.error_assign_international_awb_400 import ErrorAssignInternationalAwb400
from ...models.error_assign_international_awb_424 import ErrorAssignInternationalAwb424
from ...models.error_validation import ErrorValidation
from typing import cast



def _get_kwargs(
    *,
    body: AssignInternationalAwbBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/international/courier/assign/awb",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation | None:
    if response.status_code == 200:
        response_200 = AssignInternationalAwbResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorAssignInternationalAwb400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = ErrorValidation.from_dict(response.json())



        return response_422

    if response.status_code == 424:
        response_424 = ErrorAssignInternationalAwb424.from_dict(response.json())



        return response_424

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AssignInternationalAwbBody,

) -> Response[AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation]:
    """ AWB Assignment

     **What it does:** Assigns a courier and an AWB to an international shipment.

    **When to use it:** Use it after the international order is created. Read the shipment with
    [`getShipment`](/api/v1/ops/getShipment/) first and do not call it when `awb` is already set.

    **Cost and side effects:** Books the courier and charges the shipping cost to your wallet. Below the
    minimum wallet balance no AWB is assigned (`status_code: 350`) ([wallet costs](/guides/rate-limits-
    and-retries/#no-test-environment)). A shipment that already has an AWB is refused with `AWB is
    already assigned` ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cancel the shipment with [`cancelShipments`](/api/v1/ops/cancelShipments/) before
    it is Out for Pickup.

    This API can be used to assign the AWB (Air Waybill Number) to your shipment. The AWB is a unique
    number that helps you track the shipment and get details about it.

    Args:
        body (AssignInternationalAwbBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation]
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
    body: AssignInternationalAwbBody,

) -> AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation | None:
    """ AWB Assignment

     **What it does:** Assigns a courier and an AWB to an international shipment.

    **When to use it:** Use it after the international order is created. Read the shipment with
    [`getShipment`](/api/v1/ops/getShipment/) first and do not call it when `awb` is already set.

    **Cost and side effects:** Books the courier and charges the shipping cost to your wallet. Below the
    minimum wallet balance no AWB is assigned (`status_code: 350`) ([wallet costs](/guides/rate-limits-
    and-retries/#no-test-environment)). A shipment that already has an AWB is refused with `AWB is
    already assigned` ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cancel the shipment with [`cancelShipments`](/api/v1/ops/cancelShipments/) before
    it is Out for Pickup.

    This API can be used to assign the AWB (Air Waybill Number) to your shipment. The AWB is a unique
    number that helps you track the shipment and get details about it.

    Args:
        body (AssignInternationalAwbBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AssignInternationalAwbBody,

) -> Response[AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation]:
    """ AWB Assignment

     **What it does:** Assigns a courier and an AWB to an international shipment.

    **When to use it:** Use it after the international order is created. Read the shipment with
    [`getShipment`](/api/v1/ops/getShipment/) first and do not call it when `awb` is already set.

    **Cost and side effects:** Books the courier and charges the shipping cost to your wallet. Below the
    minimum wallet balance no AWB is assigned (`status_code: 350`) ([wallet costs](/guides/rate-limits-
    and-retries/#no-test-environment)). A shipment that already has an AWB is refused with `AWB is
    already assigned` ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cancel the shipment with [`cancelShipments`](/api/v1/ops/cancelShipments/) before
    it is Out for Pickup.

    This API can be used to assign the AWB (Air Waybill Number) to your shipment. The AWB is a unique
    number that helps you track the shipment and get details about it.

    Args:
        body (AssignInternationalAwbBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation]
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
    body: AssignInternationalAwbBody,

) -> AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation | None:
    """ AWB Assignment

     **What it does:** Assigns a courier and an AWB to an international shipment.

    **When to use it:** Use it after the international order is created. Read the shipment with
    [`getShipment`](/api/v1/ops/getShipment/) first and do not call it when `awb` is already set.

    **Cost and side effects:** Books the courier and charges the shipping cost to your wallet. Below the
    minimum wallet balance no AWB is assigned (`status_code: 350`) ([wallet costs](/guides/rate-limits-
    and-retries/#no-test-environment)). A shipment that already has an AWB is refused with `AWB is
    already assigned` ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-
    retries)).

    **How to undo:** Cancel the shipment with [`cancelShipments`](/api/v1/ops/cancelShipments/) before
    it is Out for Pickup.

    This API can be used to assign the AWB (Air Waybill Number) to your shipment. The AWB is a unique
    number that helps you track the shipment and get details about it.

    Args:
        body (AssignInternationalAwbBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssignInternationalAwbResponse200 | Error | ErrorAssignInternationalAwb400 | ErrorAssignInternationalAwb424 | ErrorValidation
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
