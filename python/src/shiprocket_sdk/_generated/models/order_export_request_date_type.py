from typing import Literal

OrderExportRequestDateType = Literal['assign_date', 'awb_assign_date', 'date_created_at', 'delivered_date', 'rto_delivered_date', 'rto_initiated_date', 'rto_ndr_date', 'shipped_date']

ORDER_EXPORT_REQUEST_DATE_TYPE_VALUES: set[OrderExportRequestDateType] = { 'assign_date', 'awb_assign_date', 'date_created_at', 'delivered_date', 'rto_delivered_date', 'rto_initiated_date', 'rto_ndr_date', 'shipped_date',  }

def check_order_export_request_date_type(value: str) -> OrderExportRequestDateType:
    if value in ORDER_EXPORT_REQUEST_DATE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_EXPORT_REQUEST_DATE_TYPE_VALUES!r}")
