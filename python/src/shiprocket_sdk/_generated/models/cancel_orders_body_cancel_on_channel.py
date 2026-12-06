from typing import Literal

CancelOrdersBodyCancelOnChannel = Literal[0, 1]

CANCEL_ORDERS_BODY_CANCEL_ON_CHANNEL_VALUES: set[CancelOrdersBodyCancelOnChannel] = { 0, 1,  }

def check_cancel_orders_body_cancel_on_channel(value: int) -> CancelOrdersBodyCancelOnChannel:
    if value in CANCEL_ORDERS_BODY_CANCEL_ON_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CANCEL_ORDERS_BODY_CANCEL_ON_CHANNEL_VALUES!r}")
