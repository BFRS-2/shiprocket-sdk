from typing import Literal

ListOrdersFbsAllOrders = Literal[0, 1]

LIST_ORDERS_FBS_ALL_ORDERS_VALUES: set[ListOrdersFbsAllOrders] = { 0, 1,  }

def check_list_orders_fbs_all_orders(value: int) -> ListOrdersFbsAllOrders:
    if value in LIST_ORDERS_FBS_ALL_ORDERS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ORDERS_FBS_ALL_ORDERS_VALUES!r}")
