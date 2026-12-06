from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.error_get_order_400 import ErrorGetOrder400
from ...models.get_order_response_200 import GetOrderResponse200
from ...models.get_order_response_429 import GetOrderResponse429
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    date: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["date"] = date


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/orders/show/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429 | None:
    if response.status_code == 200:
        response_200 = GetOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ErrorGetOrder400.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = GetOrderResponse429.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    date: str | Unset = UNSET,

) -> Response[Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429]:
    """ Get Specific Order Details

     Get the order and shipment details of a particular order through this API by passing the Shiprocket
    order_id in the endpoint URL itself — type in your order_id in place of {id}.

    No other body parameters are required.

    **Note:**

    For SRF orders, you'll receive an extra parameter viz., fulfillment_status. This key will have four
    values:

    *   Ready to Pack, 
    *   Packed
    *   Added to Picklist
    *   Picked up


    #### Path:

    | **EXAMPLE** |
    | --- |
    | [https://apiv2.shiprocket.in/v1/external/orders/show/16167171](https://apiv2.shiprocket.in/v1/exte
    rnal/orders/show/16167171) |

    Args:
        id (int):
        date (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429]
     """


    kwargs = _get_kwargs(
        id=id,
date=date,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    date: str | Unset = UNSET,

) -> Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429 | None:
    """ Get Specific Order Details

     Get the order and shipment details of a particular order through this API by passing the Shiprocket
    order_id in the endpoint URL itself — type in your order_id in place of {id}.

    No other body parameters are required.

    **Note:**

    For SRF orders, you'll receive an extra parameter viz., fulfillment_status. This key will have four
    values:

    *   Ready to Pack, 
    *   Packed
    *   Added to Picklist
    *   Picked up


    #### Path:

    | **EXAMPLE** |
    | --- |
    | [https://apiv2.shiprocket.in/v1/external/orders/show/16167171](https://apiv2.shiprocket.in/v1/exte
    rnal/orders/show/16167171) |

    Args:
        id (int):
        date (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429
     """


    return sync_detailed(
        id=id,
client=client,
date=date,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    date: str | Unset = UNSET,

) -> Response[Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429]:
    """ Get Specific Order Details

     Get the order and shipment details of a particular order through this API by passing the Shiprocket
    order_id in the endpoint URL itself — type in your order_id in place of {id}.

    No other body parameters are required.

    **Note:**

    For SRF orders, you'll receive an extra parameter viz., fulfillment_status. This key will have four
    values:

    *   Ready to Pack, 
    *   Packed
    *   Added to Picklist
    *   Picked up


    #### Path:

    | **EXAMPLE** |
    | --- |
    | [https://apiv2.shiprocket.in/v1/external/orders/show/16167171](https://apiv2.shiprocket.in/v1/exte
    rnal/orders/show/16167171) |

    Args:
        id (int):
        date (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429]
     """


    kwargs = _get_kwargs(
        id=id,
date=date,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    date: str | Unset = UNSET,

) -> Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429 | None:
    """ Get Specific Order Details

     Get the order and shipment details of a particular order through this API by passing the Shiprocket
    order_id in the endpoint URL itself — type in your order_id in place of {id}.

    No other body parameters are required.

    **Note:**

    For SRF orders, you'll receive an extra parameter viz., fulfillment_status. This key will have four
    values:

    *   Ready to Pack, 
    *   Packed
    *   Added to Picklist
    *   Picked up


    #### Path:

    | **EXAMPLE** |
    | --- |
    | [https://apiv2.shiprocket.in/v1/external/orders/show/16167171](https://apiv2.shiprocket.in/v1/exte
    rnal/orders/show/16167171) |

    Args:
        id (int):
        date (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ErrorGetOrder400 | GetOrderResponse200 | GetOrderResponse429
     """


    return (await asyncio_detailed(
        id=id,
client=client,
date=date,

    )).parsed
