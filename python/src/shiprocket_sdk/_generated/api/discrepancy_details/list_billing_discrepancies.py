from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_billing_discrepancies_response_200 import ListBillingDiscrepanciesResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = UNSET,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'id',

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["page"] = page

    params["per_page"] = per_page

    params["sort"] = sort

    params["sort_by"] = sort_by


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/billing/discrepancy",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListBillingDiscrepanciesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListBillingDiscrepanciesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListBillingDiscrepanciesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = UNSET,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'id',

) -> Response[Error | ListBillingDiscrepanciesResponse200]:
    """ Get Discrepancy Data

     Get the discrepancy data associated with your account, if any.
    No parameters are required to use this API.

    The data is displayed in JSON format.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):
        sort (str | Unset):  Default: 'DESC'.
        sort_by (str | Unset):  Default: 'id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListBillingDiscrepanciesResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = UNSET,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'id',

) -> Error | ListBillingDiscrepanciesResponse200 | None:
    """ Get Discrepancy Data

     Get the discrepancy data associated with your account, if any.
    No parameters are required to use this API.

    The data is displayed in JSON format.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):
        sort (str | Unset):  Default: 'DESC'.
        sort_by (str | Unset):  Default: 'id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListBillingDiscrepanciesResponse200
     """


    return sync_detailed(
        client=client,
from_=from_,
to=to,
page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = UNSET,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'id',

) -> Response[Error | ListBillingDiscrepanciesResponse200]:
    """ Get Discrepancy Data

     Get the discrepancy data associated with your account, if any.
    No parameters are required to use this API.

    The data is displayed in JSON format.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):
        sort (str | Unset):  Default: 'DESC'.
        sort_by (str | Unset):  Default: 'id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListBillingDiscrepanciesResponse200]
     """


    kwargs = _get_kwargs(
        from_=from_,
to=to,
page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = UNSET,
    sort: str | Unset = 'DESC',
    sort_by: str | Unset = 'id',

) -> Error | ListBillingDiscrepanciesResponse200 | None:
    """ Get Discrepancy Data

     Get the discrepancy data associated with your account, if any.
    No parameters are required to use this API.

    The data is displayed in JSON format.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):
        sort (str | Unset):  Default: 'DESC'.
        sort_by (str | Unset):  Default: 'id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListBillingDiscrepanciesResponse200
     """


    return (await asyncio_detailed(
        client=client,
from_=from_,
to=to,
page=page,
per_page=per_page,
sort=sort,
sort_by=sort_by,

    )).parsed
