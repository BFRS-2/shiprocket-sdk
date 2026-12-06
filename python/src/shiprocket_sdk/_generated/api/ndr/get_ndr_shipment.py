from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_minimal import ErrorMinimal
from ...models.get_ndr_shipment_response_200 import GetNdrShipmentResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    awb: str,
    *,
    status: str | Unset = 'pending',
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["status"] = status

    params["sort"] = sort

    params["per_page"] = per_page

    params["page"] = page

    params["from"] = from_

    params["to"] = to

    params["updated_from"] = updated_from

    params["updated_to"] = updated_to

    params["reasons"] = reasons

    params["attempts"] = attempts

    params["search"] = search


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ndr/{awb}".format(awb=quote(str(awb), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorMinimal | GetNdrShipmentResponse200 | None:
    if response.status_code == 200:
        response_200 = GetNdrShipmentResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = ErrorMinimal.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorMinimal | GetNdrShipmentResponse200]:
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
    status: str | Unset = 'pending',
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[Error | ErrorMinimal | GetNdrShipmentResponse200]:
    """ Get Specific NDR Shipment Details

     Get the shipment details of a particular order through this API by passing the AWB number in the
    endpoint URL itself. You can get the details like AWB, NDR Attempt, NDR Reason, Customer Details,
    Product Details, Courier.

    Type in your AWB code in place of {AWB}. No other body parameters are required.

    #### Path:

    |       **EXAMPLE**       	|
    |:-----------------------:	|
    | https://apiv2.shiprocket.in/v1/external/ndr/94711332 	|

    Args:
        awb (str):
        status (str | Unset):  Default: 'pending'.
        sort (str | Unset):
        per_page (int | Unset):  Default: 15.
        page (int | Unset):  Default: 1.
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        reasons (str | Unset):
        attempts (int | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | GetNdrShipmentResponse200]
     """


    kwargs = _get_kwargs(
        awb=awb,
status=status,
sort=sort,
per_page=per_page,
page=page,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
reasons=reasons,
attempts=attempts,
search=search,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    awb: str,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = 'pending',
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Error | ErrorMinimal | GetNdrShipmentResponse200 | None:
    """ Get Specific NDR Shipment Details

     Get the shipment details of a particular order through this API by passing the AWB number in the
    endpoint URL itself. You can get the details like AWB, NDR Attempt, NDR Reason, Customer Details,
    Product Details, Courier.

    Type in your AWB code in place of {AWB}. No other body parameters are required.

    #### Path:

    |       **EXAMPLE**       	|
    |:-----------------------:	|
    | https://apiv2.shiprocket.in/v1/external/ndr/94711332 	|

    Args:
        awb (str):
        status (str | Unset):  Default: 'pending'.
        sort (str | Unset):
        per_page (int | Unset):  Default: 15.
        page (int | Unset):  Default: 1.
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        reasons (str | Unset):
        attempts (int | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | GetNdrShipmentResponse200
     """


    return sync_detailed(
        awb=awb,
client=client,
status=status,
sort=sort,
per_page=per_page,
page=page,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
reasons=reasons,
attempts=attempts,
search=search,

    ).parsed

async def asyncio_detailed(
    awb: str,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = 'pending',
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Response[Error | ErrorMinimal | GetNdrShipmentResponse200]:
    """ Get Specific NDR Shipment Details

     Get the shipment details of a particular order through this API by passing the AWB number in the
    endpoint URL itself. You can get the details like AWB, NDR Attempt, NDR Reason, Customer Details,
    Product Details, Courier.

    Type in your AWB code in place of {AWB}. No other body parameters are required.

    #### Path:

    |       **EXAMPLE**       	|
    |:-----------------------:	|
    | https://apiv2.shiprocket.in/v1/external/ndr/94711332 	|

    Args:
        awb (str):
        status (str | Unset):  Default: 'pending'.
        sort (str | Unset):
        per_page (int | Unset):  Default: 15.
        page (int | Unset):  Default: 1.
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        reasons (str | Unset):
        attempts (int | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorMinimal | GetNdrShipmentResponse200]
     """


    kwargs = _get_kwargs(
        awb=awb,
status=status,
sort=sort,
per_page=per_page,
page=page,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
reasons=reasons,
attempts=attempts,
search=search,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    awb: str,
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = 'pending',
    sort: str | Unset = UNSET,
    per_page: int | Unset = 15,
    page: int | Unset = 1,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    updated_to: str | Unset = UNSET,
    reasons: str | Unset = UNSET,
    attempts: int | Unset = UNSET,
    search: str | Unset = UNSET,

) -> Error | ErrorMinimal | GetNdrShipmentResponse200 | None:
    """ Get Specific NDR Shipment Details

     Get the shipment details of a particular order through this API by passing the AWB number in the
    endpoint URL itself. You can get the details like AWB, NDR Attempt, NDR Reason, Customer Details,
    Product Details, Courier.

    Type in your AWB code in place of {AWB}. No other body parameters are required.

    #### Path:

    |       **EXAMPLE**       	|
    |:-----------------------:	|
    | https://apiv2.shiprocket.in/v1/external/ndr/94711332 	|

    Args:
        awb (str):
        status (str | Unset):  Default: 'pending'.
        sort (str | Unset):
        per_page (int | Unset):  Default: 15.
        page (int | Unset):  Default: 1.
        from_ (str | Unset):
        to (str | Unset):
        updated_from (str | Unset):
        updated_to (str | Unset):
        reasons (str | Unset):
        attempts (int | Unset):
        search (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorMinimal | GetNdrShipmentResponse200
     """


    return (await asyncio_detailed(
        awb=awb,
client=client,
status=status,
sort=sort,
per_page=per_page,
page=page,
from_=from_,
to=to,
updated_from=updated_from,
updated_to=updated_to,
reasons=reasons,
attempts=attempts,
search=search,

    )).parsed
