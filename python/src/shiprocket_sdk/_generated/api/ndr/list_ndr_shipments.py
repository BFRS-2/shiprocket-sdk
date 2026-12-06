from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_minimal import ErrorMinimal
from ...models.list_ndr_shipments_response_200 import ListNdrShipmentsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: str | Unset = 'pending',
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    params["from"] = from_

    params["to"] = to

    params["updated_from"] = updated_from

    params["updated_to"] = updated_to

    params["reasons"] = reasons

    params["attempts"] = attempts

    params["search"] = search

    params["sort"] = sort

    params["per_page"] = per_page

    params["page"] = page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ndr/all",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorMinimal | ListNdrShipmentsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListNdrShipmentsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = ErrorMinimal.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorMinimal | ListNdrShipmentsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = 'pending',
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,

) -> Response[Error | ErrorMinimal | ListNdrShipmentsResponse200]:
    """ Get All NDR Shipments

     This API call will display a list of all the shipments that are in NDR in your Shiprocket account.

    You can also sort and filter the data according to your needs by passing the optional parameters.
    Not passing anything will display the data in the default format.

    Args:
        status (str | Unset):  Default: 'pending'.
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        reasons (str | Unset):
        attempts (int | Unset):
        search (str | Unset):
        sort (str | Unset):
        per_page (int | Unset):  Default: 15.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | ListNdrShipmentsResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
reasons=reasons,
attempts=attempts,
search=search,
sort=sort,
per_page=per_page,
page=page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = 'pending',
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,

) -> Error | ErrorMinimal | ListNdrShipmentsResponse200 | None:
    """ Get All NDR Shipments

     This API call will display a list of all the shipments that are in NDR in your Shiprocket account.

    You can also sort and filter the data according to your needs by passing the optional parameters.
    Not passing anything will display the data in the default format.

    Args:
        status (str | Unset):  Default: 'pending'.
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        reasons (str | Unset):
        attempts (int | Unset):
        search (str | Unset):
        sort (str | Unset):
        per_page (int | Unset):  Default: 15.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | ListNdrShipmentsResponse200
     """


    return sync_detailed(
        client=client,
status=status,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
reasons=reasons,
attempts=attempts,
search=search,
sort=sort,
per_page=per_page,
page=page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = 'pending',
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,

) -> Response[Error | ErrorMinimal | ListNdrShipmentsResponse200]:
    """ Get All NDR Shipments

     This API call will display a list of all the shipments that are in NDR in your Shiprocket account.

    You can also sort and filter the data according to your needs by passing the optional parameters.
    Not passing anything will display the data in the default format.

    Args:
        status (str | Unset):  Default: 'pending'.
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        reasons (str | Unset):
        attempts (int | Unset):
        search (str | Unset):
        sort (str | Unset):
        per_page (int | Unset):  Default: 15.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | ListNdrShipmentsResponse200]
     """


    kwargs = _get_kwargs(
        status=status,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
reasons=reasons,
attempts=attempts,
search=search,
sort=sort,
per_page=per_page,
page=page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = 'pending',
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,

) -> Error | ErrorMinimal | ListNdrShipmentsResponse200 | None:
    """ Get All NDR Shipments

     This API call will display a list of all the shipments that are in NDR in your Shiprocket account.

    You can also sort and filter the data according to your needs by passing the optional parameters.
    Not passing anything will display the data in the default format.

    Args:
        status (str | Unset):  Default: 'pending'.
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        reasons (str | Unset):
        attempts (int | Unset):
        search (str | Unset):
        sort (str | Unset):
        per_page (int | Unset):  Default: 15.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | ListNdrShipmentsResponse200
     """


    return (await asyncio_detailed(
        client=client,
status=status,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
reasons=reasons,
attempts=attempts,
search=search,
sort=sort,
per_page=per_page,
page=page,

    )).parsed
