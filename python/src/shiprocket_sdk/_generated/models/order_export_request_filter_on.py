from typing import Literal

OrderExportRequestFilterOn = Literal['awb', 'order']

ORDER_EXPORT_REQUEST_FILTER_ON_VALUES: set[OrderExportRequestFilterOn] = { 'awb', 'order',  }

def check_order_export_request_filter_on(value: str) -> OrderExportRequestFilterOn:
    if value in ORDER_EXPORT_REQUEST_FILTER_ON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_EXPORT_REQUEST_FILTER_ON_VALUES!r}")
