from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_international_bank_details_body import AddInternationalBankDetailsBody
from ...models.add_international_bank_details_response_200 import AddInternationalBankDetailsResponse200
from ...models.error import Error
from ...models.error_add_international_bank_details_422 import ErrorAddInternationalBankDetails422
from typing import cast



def _get_kwargs(
    *,
    body: AddInternationalBankDetailsBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/international/settings/add-bank-details",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422 | None:
    if response.status_code == 200:
        response_200 = AddInternationalBankDetailsResponse200.from_dict(response.json())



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
        response_422 = ErrorAddInternationalBankDetails422.from_dict(response.json())



        return response_422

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddInternationalBankDetailsBody,

) -> Response[AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422]:
    """ Add Bank Details

     **What it does:** Adds bank details to your international settings.

    **When to use it:** Use it to save the bank account for international shipping.

    **Cost and side effects:** Saves bank details on your account. No wallet charge. What a repeat of
    the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This documentation provides information about the Bank Details API, which allows you to add bank
    details for international settings. The API endpoint, parameters, request sample data, success
    response and failed response are outlined below.

    Args:
        body (AddInternationalBankDetailsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422]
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
    body: AddInternationalBankDetailsBody,

) -> AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422 | None:
    """ Add Bank Details

     **What it does:** Adds bank details to your international settings.

    **When to use it:** Use it to save the bank account for international shipping.

    **Cost and side effects:** Saves bank details on your account. No wallet charge. What a repeat of
    the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This documentation provides information about the Bank Details API, which allows you to add bank
    details for international settings. The API endpoint, parameters, request sample data, success
    response and failed response are outlined below.

    Args:
        body (AddInternationalBankDetailsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddInternationalBankDetailsBody,

) -> Response[AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422]:
    """ Add Bank Details

     **What it does:** Adds bank details to your international settings.

    **When to use it:** Use it to save the bank account for international shipping.

    **Cost and side effects:** Saves bank details on your account. No wallet charge. What a repeat of
    the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This documentation provides information about the Bank Details API, which allows you to add bank
    details for international settings. The API endpoint, parameters, request sample data, success
    response and failed response are outlined below.

    Args:
        body (AddInternationalBankDetailsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422]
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
    body: AddInternationalBankDetailsBody,

) -> AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422 | None:
    """ Add Bank Details

     **What it does:** Adds bank details to your international settings.

    **When to use it:** Use it to save the bank account for international shipping.

    **Cost and side effects:** Saves bank details on your account. No wallet charge. What a repeat of
    the same request does is not documented ([Duplicates and retries](/guides/rate-limits-and-
    retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    This documentation provides information about the Bank Details API, which allows you to add bank
    details for international settings. The API endpoint, parameters, request sample data, success
    response and failed response are outlined below.

    Args:
        body (AddInternationalBankDetailsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddInternationalBankDetailsResponse200 | Error | ErrorAddInternationalBankDetails422
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
