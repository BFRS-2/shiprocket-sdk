from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_submit_ndr_action_403 import ErrorSubmitNdrAction403
from ...models.submit_ndr_action_body import SubmitNdrActionBody
from ...models.submit_ndr_action_response_200 import SubmitNdrActionResponse200
from ...models.submit_ndr_action_response_202 import SubmitNdrActionResponse202
from typing import cast



def _get_kwargs(
    awb: str,
    *,
    body: SubmitNdrActionBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ndr/{awb}/action".format(awb=quote(str(awb), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202 | None:
    if response.status_code == 200:
        response_200 = SubmitNdrActionResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = SubmitNdrActionResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = ErrorSubmitNdrAction403.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    awb: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitNdrActionBody,

) -> Response[Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202]:
    """ Action NDR

     **What it does:** Acts on a shipment in NDR: re-attempt delivery, report a fake attempt, or return
    it to origin (RTO).

    **When to use it:** Use it after a failed delivery attempt. Read the NDR with
    [`getNdrShipment`](/api/v1/ops/getNdrShipment/) first.

    **Cost and side effects:** Sends the instruction to the courier. No wallet charge is documented.
    What a repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API will let you take actions like Reattempt and RTO on the shipments that are in NDR.

    Args:
        awb (str):
        body (SubmitNdrActionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202]
     """


    kwargs = _get_kwargs(
        awb=awb,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    awb: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitNdrActionBody,

) -> Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202 | None:
    """ Action NDR

     **What it does:** Acts on a shipment in NDR: re-attempt delivery, report a fake attempt, or return
    it to origin (RTO).

    **When to use it:** Use it after a failed delivery attempt. Read the NDR with
    [`getNdrShipment`](/api/v1/ops/getNdrShipment/) first.

    **Cost and side effects:** Sends the instruction to the courier. No wallet charge is documented.
    What a repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API will let you take actions like Reattempt and RTO on the shipments that are in NDR.

    Args:
        awb (str):
        body (SubmitNdrActionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202
     """


    return sync_detailed(
        awb=awb,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    awb: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitNdrActionBody,

) -> Response[Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202]:
    """ Action NDR

     **What it does:** Acts on a shipment in NDR: re-attempt delivery, report a fake attempt, or return
    it to origin (RTO).

    **When to use it:** Use it after a failed delivery attempt. Read the NDR with
    [`getNdrShipment`](/api/v1/ops/getNdrShipment/) first.

    **Cost and side effects:** Sends the instruction to the courier. No wallet charge is documented.
    What a repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API will let you take actions like Reattempt and RTO on the shipments that are in NDR.

    Args:
        awb (str):
        body (SubmitNdrActionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202]
     """


    kwargs = _get_kwargs(
        awb=awb,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    awb: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitNdrActionBody,

) -> Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202 | None:
    """ Action NDR

     **What it does:** Acts on a shipment in NDR: re-attempt delivery, report a fake attempt, or return
    it to origin (RTO).

    **When to use it:** Use it after a failed delivery attempt. Read the NDR with
    [`getNdrShipment`](/api/v1/ops/getNdrShipment/) first.

    **Cost and side effects:** Sends the instruction to the courier. No wallet charge is documented.
    What a repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This API will let you take actions like Reattempt and RTO on the shipments that are in NDR.

    Args:
        awb (str):
        body (SubmitNdrActionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorSubmitNdrAction403 | SubmitNdrActionResponse200 | SubmitNdrActionResponse202
     """


    return (await asyncio_detailed(
        awb=awb,
client=client,
body=body,

    )).parsed
