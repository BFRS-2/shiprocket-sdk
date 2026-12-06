from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_validation import ErrorValidation
from ...models.generate_label_invoice_body import GenerateLabelInvoiceBody
from ...models.generate_label_invoice_response_200 import GenerateLabelInvoiceResponse200
from typing import cast



def _get_kwargs(
    *,
    body: GenerateLabelInvoiceBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/courier/generate/label-invoice",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorValidation | GenerateLabelInvoiceResponse200 | None:
    if response.status_code == 200:
        response_200 = GenerateLabelInvoiceResponse200.from_dict(response.json())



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
        response_422 = ErrorValidation.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorValidation | GenerateLabelInvoiceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateLabelInvoiceBody,

) -> Response[Error | ErrorValidation | GenerateLabelInvoiceResponse200]:
    """ Generate Label + Invoice (Combined)

     **What it does:** Generates one PDF that holds the label and the invoice of every shipment you send.

    **When to use it:** Use it when you want both documents in one file, for 1 to 200 shipments.

    **Cost and side effects:** Creates the PDF. No wallet charge. A run that produced nothing still
    answers `200`, with `success_count` 0. What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Generates one PDF that carries, for every shipment you send, the shipping label followed by that
    shipment's invoice on the next page, in the order you sent the ids. Send between 1 and 200
    `shipment_ids`; repeated ids are counted once. The document is built while your request is open, so
    the answer carries the result rather than a job id: `file_url` is the combined PDF, `error_file_url`
    is a file listing the shipments that could not be produced, and `success_count` / `error_count` say
    how many of each there were. `completed` only tells you the run finished inside the request — a run
    that produced nothing still answers 200, with `success_count` 0 and an empty `file_url`, so read the
    counts before you use the file. Combined label and invoice is not available on reseller accounts:
    those requests are refused with 400.

    Args:
        body (GenerateLabelInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorValidation | GenerateLabelInvoiceResponse200]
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
    body: GenerateLabelInvoiceBody,

) -> Error | ErrorValidation | GenerateLabelInvoiceResponse200 | None:
    """ Generate Label + Invoice (Combined)

     **What it does:** Generates one PDF that holds the label and the invoice of every shipment you send.

    **When to use it:** Use it when you want both documents in one file, for 1 to 200 shipments.

    **Cost and side effects:** Creates the PDF. No wallet charge. A run that produced nothing still
    answers `200`, with `success_count` 0. What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Generates one PDF that carries, for every shipment you send, the shipping label followed by that
    shipment's invoice on the next page, in the order you sent the ids. Send between 1 and 200
    `shipment_ids`; repeated ids are counted once. The document is built while your request is open, so
    the answer carries the result rather than a job id: `file_url` is the combined PDF, `error_file_url`
    is a file listing the shipments that could not be produced, and `success_count` / `error_count` say
    how many of each there were. `completed` only tells you the run finished inside the request — a run
    that produced nothing still answers 200, with `success_count` 0 and an empty `file_url`, so read the
    counts before you use the file. Combined label and invoice is not available on reseller accounts:
    those requests are refused with 400.

    Args:
        body (GenerateLabelInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorValidation | GenerateLabelInvoiceResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GenerateLabelInvoiceBody,

) -> Response[Error | ErrorValidation | GenerateLabelInvoiceResponse200]:
    """ Generate Label + Invoice (Combined)

     **What it does:** Generates one PDF that holds the label and the invoice of every shipment you send.

    **When to use it:** Use it when you want both documents in one file, for 1 to 200 shipments.

    **Cost and side effects:** Creates the PDF. No wallet charge. A run that produced nothing still
    answers `200`, with `success_count` 0. What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Generates one PDF that carries, for every shipment you send, the shipping label followed by that
    shipment's invoice on the next page, in the order you sent the ids. Send between 1 and 200
    `shipment_ids`; repeated ids are counted once. The document is built while your request is open, so
    the answer carries the result rather than a job id: `file_url` is the combined PDF, `error_file_url`
    is a file listing the shipments that could not be produced, and `success_count` / `error_count` say
    how many of each there were. `completed` only tells you the run finished inside the request — a run
    that produced nothing still answers 200, with `success_count` 0 and an empty `file_url`, so read the
    counts before you use the file. Combined label and invoice is not available on reseller accounts:
    those requests are refused with 400.

    Args:
        body (GenerateLabelInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorValidation | GenerateLabelInvoiceResponse200]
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
    body: GenerateLabelInvoiceBody,

) -> Error | ErrorValidation | GenerateLabelInvoiceResponse200 | None:
    """ Generate Label + Invoice (Combined)

     **What it does:** Generates one PDF that holds the label and the invoice of every shipment you send.

    **When to use it:** Use it when you want both documents in one file, for 1 to 200 shipments.

    **Cost and side effects:** Creates the PDF. No wallet charge. A run that produced nothing still
    answers `200`, with `success_count` 0. What a repeat of the same request does is not documented
    ([Duplicates and retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Generates one PDF that carries, for every shipment you send, the shipping label followed by that
    shipment's invoice on the next page, in the order you sent the ids. Send between 1 and 200
    `shipment_ids`; repeated ids are counted once. The document is built while your request is open, so
    the answer carries the result rather than a job id: `file_url` is the combined PDF, `error_file_url`
    is a file listing the shipments that could not be produced, and `success_count` / `error_count` say
    how many of each there were. `completed` only tells you the run finished inside the request — a run
    that produced nothing still answers 200, with `success_count` 0 and an empty `file_url`, so read the
    counts before you use the file. Combined label and invoice is not available on reseller accounts:
    those requests are refused with 400.

    Args:
        body (GenerateLabelInvoiceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorValidation | GenerateLabelInvoiceResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
