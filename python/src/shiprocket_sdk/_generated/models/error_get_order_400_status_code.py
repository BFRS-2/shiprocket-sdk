from typing import Literal

ErrorGetOrder400StatusCode = Literal[400]

ERROR_GET_ORDER_400_STATUS_CODE_VALUES: set[ErrorGetOrder400StatusCode] = { 400,  }

def check_error_get_order_400_status_code(value: int) -> ErrorGetOrder400StatusCode:
    if value in ERROR_GET_ORDER_400_STATUS_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_GET_ORDER_400_STATUS_CODE_VALUES!r}")
