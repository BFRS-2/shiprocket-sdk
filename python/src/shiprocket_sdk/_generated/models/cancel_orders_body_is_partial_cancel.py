from typing import Literal

CancelOrdersBodyIsPartialCancel = Literal[0, 1]

CANCEL_ORDERS_BODY_IS_PARTIAL_CANCEL_VALUES: set[CancelOrdersBodyIsPartialCancel] = { 0, 1,  }

def check_cancel_orders_body_is_partial_cancel(value: int) -> CancelOrdersBodyIsPartialCancel:
    if value in CANCEL_ORDERS_BODY_IS_PARTIAL_CANCEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CANCEL_ORDERS_BODY_IS_PARTIAL_CANCEL_VALUES!r}")
