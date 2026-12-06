from typing import Literal

ListOrdersDateType = Literal['assign_date', 'delivered_date', 'rto_initiated_date', 'shipped_date']

LIST_ORDERS_DATE_TYPE_VALUES: set[ListOrdersDateType] = { 'assign_date', 'delivered_date', 'rto_initiated_date', 'shipped_date',  }

def check_list_orders_date_type(value: str) -> ListOrdersDateType:
    if value in LIST_ORDERS_DATE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ORDERS_DATE_TYPE_VALUES!r}")
