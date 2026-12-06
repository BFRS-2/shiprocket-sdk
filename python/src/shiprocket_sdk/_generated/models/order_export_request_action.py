from typing import Literal

OrderExportRequestAction = Literal['all_orders', 'all_returns', 'back_orders', 'generated_pickup', 'intransit_orders', 'on_hold_orders', 'process_orders', 'track', 'unprocessable_orders']

ORDER_EXPORT_REQUEST_ACTION_VALUES: set[OrderExportRequestAction] = { 'all_orders', 'all_returns', 'back_orders', 'generated_pickup', 'intransit_orders', 'on_hold_orders', 'process_orders', 'track', 'unprocessable_orders',  }

def check_order_export_request_action(value: str) -> OrderExportRequestAction:
    if value in ORDER_EXPORT_REQUEST_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_EXPORT_REQUEST_ACTION_VALUES!r}")
