from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error_list_blocked_pincodes_400 import ErrorListBlockedPincodes400
from ...models.error_list_blocked_pincodes_500 import ErrorListBlockedPincodes500
from ...models.list_blocked_pincodes_response_200_type_0 import ListBlockedPincodesResponse200Type0
from ...models.list_blocked_pincodes_response_200_type_1 import ListBlockedPincodesResponse200Type1
from ...models.list_blocked_pincodes_response_200_type_2 import ListBlockedPincodesResponse200Type2
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    is_download: str | Unset = UNSET,
    search: str | Unset = UNSET,
    per_page: int | Unset = 15,
    current_page: int | Unset = 1,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["is_download"] = is_download

    params["search"] = search

    params["per_page"] = per_page

    params["current_page"] = current_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/block-pincodes/get",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str | None:
    if response.status_code == 200:
        def _parse_response_200(data: object) -> ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = ListBlockedPincodesResponse200Type0.from_dict(data)



                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_1 = ListBlockedPincodesResponse200Type1.from_dict(data)



                return response_200_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_2 = ListBlockedPincodesResponse200Type2.from_dict(data)



            return response_200_type_2

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorListBlockedPincodes400.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = response.text
        return response_401

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 500:
        response_500 = ErrorListBlockedPincodes500.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    is_download: str | Unset = UNSET,
    search: str | Unset = UNSET,
    per_page: int | Unset = 15,
    current_page: int | Unset = 1,

) -> Response[Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str]:
    """ List blocked delivery pincodes

     Reads your delivery block list. The response mode is selected by the query parameters, in this order
    of precedence: `is_download=1` returns a CSV download link (valid for 24 hours; call again for a
    fresh link); a non-empty `search` returns the pincodes starting with that prefix; otherwise the list
    is paginated, with `per_page` capped at 15. Only delivery-blocked pincodes are returned.

    Args:
        is_download (str | Unset):
        search (str | Unset):
        per_page (int | Unset):  Default: 15.
        current_page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str]
     """


    kwargs = _get_kwargs(
        is_download=is_download,
search=search,
per_page=per_page,
current_page=current_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    is_download: str | Unset = UNSET,
    search: str | Unset = UNSET,
    per_page: int | Unset = 15,
    current_page: int | Unset = 1,

) -> Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str | None:
    """ List blocked delivery pincodes

     Reads your delivery block list. The response mode is selected by the query parameters, in this order
    of precedence: `is_download=1` returns a CSV download link (valid for 24 hours; call again for a
    fresh link); a non-empty `search` returns the pincodes starting with that prefix; otherwise the list
    is paginated, with `per_page` capped at 15. Only delivery-blocked pincodes are returned.

    Args:
        is_download (str | Unset):
        search (str | Unset):
        per_page (int | Unset):  Default: 15.
        current_page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str
     """


    return sync_detailed(
        client=client,
is_download=is_download,
search=search,
per_page=per_page,
current_page=current_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    is_download: str | Unset = UNSET,
    search: str | Unset = UNSET,
    per_page: int | Unset = 15,
    current_page: int | Unset = 1,

) -> Response[Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str]:
    """ List blocked delivery pincodes

     Reads your delivery block list. The response mode is selected by the query parameters, in this order
    of precedence: `is_download=1` returns a CSV download link (valid for 24 hours; call again for a
    fresh link); a non-empty `search` returns the pincodes starting with that prefix; otherwise the list
    is paginated, with `per_page` capped at 15. Only delivery-blocked pincodes are returned.

    Args:
        is_download (str | Unset):
        search (str | Unset):
        per_page (int | Unset):  Default: 15.
        current_page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str]
     """


    kwargs = _get_kwargs(
        is_download=is_download,
search=search,
per_page=per_page,
current_page=current_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    is_download: str | Unset = UNSET,
    search: str | Unset = UNSET,
    per_page: int | Unset = 15,
    current_page: int | Unset = 1,

) -> Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str | None:
    """ List blocked delivery pincodes

     Reads your delivery block list. The response mode is selected by the query parameters, in this order
    of precedence: `is_download=1` returns a CSV download link (valid for 24 hours; call again for a
    fresh link); a non-empty `search` returns the pincodes starting with that prefix; otherwise the list
    is paginated, with `per_page` capped at 15. Only delivery-blocked pincodes are returned.

    Args:
        is_download (str | Unset):
        search (str | Unset):
        per_page (int | Unset):  Default: 15.
        current_page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorListBlockedPincodes400 | ErrorListBlockedPincodes500 | ListBlockedPincodesResponse200Type0 | ListBlockedPincodesResponse200Type1 | ListBlockedPincodesResponse200Type2 | str
     """


    return (await asyncio_detailed(
        client=client,
is_download=is_download,
search=search,
per_page=per_page,
current_page=current_page,

    )).parsed
