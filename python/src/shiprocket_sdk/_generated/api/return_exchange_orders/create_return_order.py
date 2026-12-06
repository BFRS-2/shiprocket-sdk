from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_return_order_body import CreateReturnOrderBody
from ...models.create_return_order_response_200 import CreateReturnOrderResponse200
from ...models.error import Error
from ...models.error_create_return_order_422 import ErrorCreateReturnOrder422
from typing import cast



def _get_kwargs(
    *,
    body: CreateReturnOrderBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/create/return",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422 | None:
    if response.status_code == 200:
        response_200 = CreateReturnOrderResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 422:
        response_422 = ErrorCreateReturnOrder422.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateReturnOrderBody,

) -> Response[CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422]:
    """ Create a Return Order

     **What it does:** Creates a return order: a shipment from the buyer back to you.

    **When to use it:** Use it when a buyer returns an order, then assign the AWB with
    [`assignAwb`](/api/v1/ops/assignAwb/) and request pickup. After a timeout, check
    [`listReturnOrders`](/api/v1/ops/listReturnOrders/) before you send it again.

    **Cost and side effects:** Creates a return order. The call itself charges nothing; the AWB you
    assign next is charged to your wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-
    environment)). What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a new return order in your Shiprocket panel. Return orders are created in
    case the buyer refuses/rejects/returns a specific order.
    The parameter specifications are the same as the custom order API, with a few exceptions.

    #### <u><b>Possible return_reason values</b></u><u>:</u>

    ```
    1. Bought by Mistake
    2. Better price available
    3. Performance or quality not adequate
    4. Incompatible or not useful
    5. Product damaged, but shipping box OK
    6. Item arrived too late
    7. Missing parts or accessories
    8. Both product and shipping box damaged
    9. Wrong item was sent
    10. Item defective or doesn't work
    11. No longer needed
    12. Didn't approve purchase
    13. Inaccurate website description
    14. Return against replacement
    15. Delay Refund
    16. Delivered Late
    17. Product does not Match Description on Website
    18. Both Product & Outer Box Damaged
    19. Defective or does not work
    20. Product damaged, but outer Box OK
    21. Missing Parts or Accessories
    22. Incorrect Item Delivered
    23. Product Defective or Doesn't Work
    24. Product performance/quality is not up to my expectations
    25. Other
    26. Changed my mind
    27. Does not fit
    28. Size not as expected
    29. Item is damaged
    30. Received wrong item
    31. Parcel damaged on arrival
    32. Quality not as expected
    33. Missing Item or accessories
    34. Performance not adequate
    35. Not as described
    36. Arrived too late
    37. Order Not Received
    38. Empty Package
    39. Wrong item or Wrong colour was sent
    40. Item defective, expired, spoilt or does not work
    41. Items or parts missing
    42. Size or Quantity issues
    43. Status as delivered but order not received
    44. N/A

     ```

    Args:
        body (CreateReturnOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422]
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
    body: CreateReturnOrderBody,

) -> CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422 | None:
    """ Create a Return Order

     **What it does:** Creates a return order: a shipment from the buyer back to you.

    **When to use it:** Use it when a buyer returns an order, then assign the AWB with
    [`assignAwb`](/api/v1/ops/assignAwb/) and request pickup. After a timeout, check
    [`listReturnOrders`](/api/v1/ops/listReturnOrders/) before you send it again.

    **Cost and side effects:** Creates a return order. The call itself charges nothing; the AWB you
    assign next is charged to your wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-
    environment)). What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a new return order in your Shiprocket panel. Return orders are created in
    case the buyer refuses/rejects/returns a specific order.
    The parameter specifications are the same as the custom order API, with a few exceptions.

    #### <u><b>Possible return_reason values</b></u><u>:</u>

    ```
    1. Bought by Mistake
    2. Better price available
    3. Performance or quality not adequate
    4. Incompatible or not useful
    5. Product damaged, but shipping box OK
    6. Item arrived too late
    7. Missing parts or accessories
    8. Both product and shipping box damaged
    9. Wrong item was sent
    10. Item defective or doesn't work
    11. No longer needed
    12. Didn't approve purchase
    13. Inaccurate website description
    14. Return against replacement
    15. Delay Refund
    16. Delivered Late
    17. Product does not Match Description on Website
    18. Both Product & Outer Box Damaged
    19. Defective or does not work
    20. Product damaged, but outer Box OK
    21. Missing Parts or Accessories
    22. Incorrect Item Delivered
    23. Product Defective or Doesn't Work
    24. Product performance/quality is not up to my expectations
    25. Other
    26. Changed my mind
    27. Does not fit
    28. Size not as expected
    29. Item is damaged
    30. Received wrong item
    31. Parcel damaged on arrival
    32. Quality not as expected
    33. Missing Item or accessories
    34. Performance not adequate
    35. Not as described
    36. Arrived too late
    37. Order Not Received
    38. Empty Package
    39. Wrong item or Wrong colour was sent
    40. Item defective, expired, spoilt or does not work
    41. Items or parts missing
    42. Size or Quantity issues
    43. Status as delivered but order not received
    44. N/A

     ```

    Args:
        body (CreateReturnOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateReturnOrderBody,

) -> Response[CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422]:
    """ Create a Return Order

     **What it does:** Creates a return order: a shipment from the buyer back to you.

    **When to use it:** Use it when a buyer returns an order, then assign the AWB with
    [`assignAwb`](/api/v1/ops/assignAwb/) and request pickup. After a timeout, check
    [`listReturnOrders`](/api/v1/ops/listReturnOrders/) before you send it again.

    **Cost and side effects:** Creates a return order. The call itself charges nothing; the AWB you
    assign next is charged to your wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-
    environment)). What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a new return order in your Shiprocket panel. Return orders are created in
    case the buyer refuses/rejects/returns a specific order.
    The parameter specifications are the same as the custom order API, with a few exceptions.

    #### <u><b>Possible return_reason values</b></u><u>:</u>

    ```
    1. Bought by Mistake
    2. Better price available
    3. Performance or quality not adequate
    4. Incompatible or not useful
    5. Product damaged, but shipping box OK
    6. Item arrived too late
    7. Missing parts or accessories
    8. Both product and shipping box damaged
    9. Wrong item was sent
    10. Item defective or doesn't work
    11. No longer needed
    12. Didn't approve purchase
    13. Inaccurate website description
    14. Return against replacement
    15. Delay Refund
    16. Delivered Late
    17. Product does not Match Description on Website
    18. Both Product & Outer Box Damaged
    19. Defective or does not work
    20. Product damaged, but outer Box OK
    21. Missing Parts or Accessories
    22. Incorrect Item Delivered
    23. Product Defective or Doesn't Work
    24. Product performance/quality is not up to my expectations
    25. Other
    26. Changed my mind
    27. Does not fit
    28. Size not as expected
    29. Item is damaged
    30. Received wrong item
    31. Parcel damaged on arrival
    32. Quality not as expected
    33. Missing Item or accessories
    34. Performance not adequate
    35. Not as described
    36. Arrived too late
    37. Order Not Received
    38. Empty Package
    39. Wrong item or Wrong colour was sent
    40. Item defective, expired, spoilt or does not work
    41. Items or parts missing
    42. Size or Quantity issues
    43. Status as delivered but order not received
    44. N/A

     ```

    Args:
        body (CreateReturnOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422]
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
    body: CreateReturnOrderBody,

) -> CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422 | None:
    """ Create a Return Order

     **What it does:** Creates a return order: a shipment from the buyer back to you.

    **When to use it:** Use it when a buyer returns an order, then assign the AWB with
    [`assignAwb`](/api/v1/ops/assignAwb/) and request pickup. After a timeout, check
    [`listReturnOrders`](/api/v1/ops/listReturnOrders/) before you send it again.

    **Cost and side effects:** Creates a return order. The call itself charges nothing; the AWB you
    assign next is charged to your wallet ([wallet costs](/guides/rate-limits-and-retries/#no-test-
    environment)). What a repeat of the same request does is not documented ([Duplicates and
    retries](/guides/rate-limits-and-retries/#duplicates-and-retries)).

    **How to undo:** Cannot be undone through the API.

    Use this API to create a new return order in your Shiprocket panel. Return orders are created in
    case the buyer refuses/rejects/returns a specific order.
    The parameter specifications are the same as the custom order API, with a few exceptions.

    #### <u><b>Possible return_reason values</b></u><u>:</u>

    ```
    1. Bought by Mistake
    2. Better price available
    3. Performance or quality not adequate
    4. Incompatible or not useful
    5. Product damaged, but shipping box OK
    6. Item arrived too late
    7. Missing parts or accessories
    8. Both product and shipping box damaged
    9. Wrong item was sent
    10. Item defective or doesn't work
    11. No longer needed
    12. Didn't approve purchase
    13. Inaccurate website description
    14. Return against replacement
    15. Delay Refund
    16. Delivered Late
    17. Product does not Match Description on Website
    18. Both Product & Outer Box Damaged
    19. Defective or does not work
    20. Product damaged, but outer Box OK
    21. Missing Parts or Accessories
    22. Incorrect Item Delivered
    23. Product Defective or Doesn't Work
    24. Product performance/quality is not up to my expectations
    25. Other
    26. Changed my mind
    27. Does not fit
    28. Size not as expected
    29. Item is damaged
    30. Received wrong item
    31. Parcel damaged on arrival
    32. Quality not as expected
    33. Missing Item or accessories
    34. Performance not adequate
    35. Not as described
    36. Arrived too late
    37. Order Not Received
    38. Empty Package
    39. Wrong item or Wrong colour was sent
    40. Item defective, expired, spoilt or does not work
    41. Items or parts missing
    42. Size or Quantity issues
    43. Status as delivered but order not received
    44. N/A

     ```

    Args:
        body (CreateReturnOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateReturnOrderResponse200 | Error | ErrorCreateReturnOrder422
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
