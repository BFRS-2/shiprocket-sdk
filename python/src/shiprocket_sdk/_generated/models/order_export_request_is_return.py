from typing import Literal

OrderExportRequestIsReturn = Literal[0, 1]

ORDER_EXPORT_REQUEST_IS_RETURN_VALUES: set[OrderExportRequestIsReturn] = { 0, 1,  }

def check_order_export_request_is_return(value: int) -> OrderExportRequestIsReturn:
    if value in ORDER_EXPORT_REQUEST_IS_RETURN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_EXPORT_REQUEST_IS_RETURN_VALUES!r}")
