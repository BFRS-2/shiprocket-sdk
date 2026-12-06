from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_international_shipment_body import CreateInternationalShipmentBody
from ...models.create_international_shipment_response_200 import CreateInternationalShipmentResponse200
from ...models.error import Error
from ...models.error_validation import ErrorValidation
from typing import cast



def _get_kwargs(
    *,
    body: CreateInternationalShipmentBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/international/shipments/create/forward-shipment",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateInternationalShipmentResponse200 | Error | ErrorValidation | None:
    if response.status_code == 200:
        response_200 = CreateInternationalShipmentResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateInternationalShipmentResponse200 | Error | ErrorValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateInternationalShipmentBody,

) -> Response[CreateInternationalShipmentResponse200 | Error | ErrorValidation]:
    """ International Wrapper API

     **What it does:** Creates an international order, assigns the AWB, requests pickup and generates the
    label and manifest in one call.

    **When to use it:** Use it when you want the whole international forward flow in one request. Before
    you send it again, look the order up with [`listOrders`](/api/v1/ops/listOrders/).

    **Cost and side effects:** Creates an order, books the courier and charges the shipping cost to your
    wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). What a repeat of the
    same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). Once an AWB is
    assigned, this also cancels the shipment with the courier.

    Use this API to do multiple tasks in one go, namely creating a quick order, requesting its shipment,
    pickup generation generating the label and the manifest for the same order.

    This API integrates several other APIs to perform all these tasks together.

    Args:
        body (CreateInternationalShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateInternationalShipmentResponse200 | Error | ErrorValidation]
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
    body: CreateInternationalShipmentBody,

) -> CreateInternationalShipmentResponse200 | Error | ErrorValidation | None:
    """ International Wrapper API

     **What it does:** Creates an international order, assigns the AWB, requests pickup and generates the
    label and manifest in one call.

    **When to use it:** Use it when you want the whole international forward flow in one request. Before
    you send it again, look the order up with [`listOrders`](/api/v1/ops/listOrders/).

    **Cost and side effects:** Creates an order, books the courier and charges the shipping cost to your
    wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). What a repeat of the
    same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). Once an AWB is
    assigned, this also cancels the shipment with the courier.

    Use this API to do multiple tasks in one go, namely creating a quick order, requesting its shipment,
    pickup generation generating the label and the manifest for the same order.

    This API integrates several other APIs to perform all these tasks together.

    Args:
        body (CreateInternationalShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateInternationalShipmentResponse200 | Error | ErrorValidation
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateInternationalShipmentBody,

) -> Response[CreateInternationalShipmentResponse200 | Error | ErrorValidation]:
    """ International Wrapper API

     **What it does:** Creates an international order, assigns the AWB, requests pickup and generates the
    label and manifest in one call.

    **When to use it:** Use it when you want the whole international forward flow in one request. Before
    you send it again, look the order up with [`listOrders`](/api/v1/ops/listOrders/).

    **Cost and side effects:** Creates an order, books the courier and charges the shipping cost to your
    wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). What a repeat of the
    same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). Once an AWB is
    assigned, this also cancels the shipment with the courier.

    Use this API to do multiple tasks in one go, namely creating a quick order, requesting its shipment,
    pickup generation generating the label and the manifest for the same order.

    This API integrates several other APIs to perform all these tasks together.

    Args:
        body (CreateInternationalShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateInternationalShipmentResponse200 | Error | ErrorValidation]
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
    body: CreateInternationalShipmentBody,

) -> CreateInternationalShipmentResponse200 | Error | ErrorValidation | None:
    """ International Wrapper API

     **What it does:** Creates an international order, assigns the AWB, requests pickup and generates the
    label and manifest in one call.

    **When to use it:** Use it when you want the whole international forward flow in one request. Before
    you send it again, look the order up with [`listOrders`](/api/v1/ops/listOrders/).

    **Cost and side effects:** Creates an order, books the courier and charges the shipping cost to your
    wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-environment)). What a repeat of the
    same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cancel the order with [`cancelOrders`](/api/v1/ops/cancelOrders/). Once an AWB is
    assigned, this also cancels the shipment with the courier.

    Use this API to do multiple tasks in one go, namely creating a quick order, requesting its shipment,
    pickup generation generating the label and the manifest for the same order.

    This API integrates several other APIs to perform all these tasks together.

    Args:
        body (CreateInternationalShipmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateInternationalShipmentResponse200 | Error | ErrorValidation
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
