from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_generate_label_422 import ErrorGenerateLabel422
from ...models.generate_label_body import GenerateLabelBody
from ...models.generate_label_response_200 import GenerateLabelResponse200
from typing import cast



def _get_kwargs(
    *,
    body: GenerateLabelBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/courier/generate/label",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorGenerateLabel422 | GenerateLabelResponse200 | None:
    if response.status_code == 200:
        response_200 = GenerateLabelResponse200.from_dict(response.json())



        return response_200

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
        response_422 = ErrorGenerateLabel422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorGenerateLabel422 | GenerateLabelResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateLabelBody,

) -> Response[Error | ErrorGenerateLabel422 | GenerateLabelResponse200]:
    """ Generate Label

     **What it does:** Generates the shipping label PDF for shipments and returns its URL.

    **When to use it:** Use it after the AWB is assigned with [`assignAwb`](/api/v1/ops/assignAwb/).

    **Cost and side effects:** Creates the label. No wallet charge. A failure shows as `label_created:
    0`. What a repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Generate the label of order by passing the shipment id in the form of an array.
    This API displays the URL of the generated label.

    **Note:**
    - The AWB must be assigned to the shipment to generate the label.
    - 'shipment_id' must be passed as an array.

    Args:
        body (GenerateLabelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGenerateLabel422 | GenerateLabelResponse200]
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
    body: GenerateLabelBody,

) -> Error | ErrorGenerateLabel422 | GenerateLabelResponse200 | None:
    """ Generate Label

     **What it does:** Generates the shipping label PDF for shipments and returns its URL.

    **When to use it:** Use it after the AWB is assigned with [`assignAwb`](/api/v1/ops/assignAwb/).

    **Cost and side effects:** Creates the label. No wallet charge. A failure shows as `label_created:
    0`. What a repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Generate the label of order by passing the shipment id in the form of an array.
    This API displays the URL of the generated label.

    **Note:**
    - The AWB must be assigned to the shipment to generate the label.
    - 'shipment_id' must be passed as an array.

    Args:
        body (GenerateLabelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGenerateLabel422 | GenerateLabelResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateLabelBody,

) -> Response[Error | ErrorGenerateLabel422 | GenerateLabelResponse200]:
    """ Generate Label

     **What it does:** Generates the shipping label PDF for shipments and returns its URL.

    **When to use it:** Use it after the AWB is assigned with [`assignAwb`](/api/v1/ops/assignAwb/).

    **Cost and side effects:** Creates the label. No wallet charge. A failure shows as `label_created:
    0`. What a repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Generate the label of order by passing the shipment id in the form of an array.
    This API displays the URL of the generated label.

    **Note:**
    - The AWB must be assigned to the shipment to generate the label.
    - 'shipment_id' must be passed as an array.

    Args:
        body (GenerateLabelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGenerateLabel422 | GenerateLabelResponse200]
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
    body: GenerateLabelBody,

) -> Error | ErrorGenerateLabel422 | GenerateLabelResponse200 | None:
    """ Generate Label

     **What it does:** Generates the shipping label PDF for shipments and returns its URL.

    **When to use it:** Use it after the AWB is assigned with [`assignAwb`](/api/v1/ops/assignAwb/).

    **Cost and side effects:** Creates the label. No wallet charge. A failure shows as `label_created:
    0`. What a repeat of the same request does is not documented ([Duplicates and retries](/guides/rate-
    limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Generate the label of order by passing the shipment id in the form of an array.
    This API displays the URL of the generated label.

    **Note:**
    - The AWB must be assigned to the shipment to generate the label.
    - 'shipment_id' must be passed as an array.

    Args:
        body (GenerateLabelBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGenerateLabel422 | GenerateLabelResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
