from typing import Literal

ErrorGetOrder400Message = Literal['Order ID not found']

ERROR_GET_ORDER_400_MESSAGE_VALUES: set[ErrorGetOrder400Message] = { 'Order ID not found',  }

def check_error_get_order_400_message(value: str) -> ErrorGetOrder400Message:
    if value in ERROR_GET_ORDER_400_MESSAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_GET_ORDER_400_MESSAGE_VALUES!r}")
