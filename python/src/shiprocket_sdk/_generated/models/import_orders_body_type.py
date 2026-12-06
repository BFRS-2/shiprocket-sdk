from typing import Literal

ImportOrdersBodyType = Literal['bulk-cancel', 'return-acknowledge', 'update', 'update-awb-order', 'upload']

IMPORT_ORDERS_BODY_TYPE_VALUES: set[ImportOrdersBodyType] = { 'bulk-cancel', 'return-acknowledge', 'update', 'update-awb-order', 'upload',  }

def check_import_orders_body_type(value: str) -> ImportOrdersBodyType:
    if value in IMPORT_ORDERS_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {IMPORT_ORDERS_BODY_TYPE_VALUES!r}")
