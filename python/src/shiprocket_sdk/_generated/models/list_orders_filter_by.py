from typing import Literal

ListOrdersFilterBy = Literal['channel_order_id', 'delivery_country', 'payment_method', 'status']

LIST_ORDERS_FILTER_BY_VALUES: set[ListOrdersFilterBy] = { 'channel_order_id', 'delivery_country', 'payment_method', 'status',  }

def check_list_orders_filter_by(value: str) -> ListOrdersFilterBy:
    if value in LIST_ORDERS_FILTER_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ORDERS_FILTER_BY_VALUES!r}")
