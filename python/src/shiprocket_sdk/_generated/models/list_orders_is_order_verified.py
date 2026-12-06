from typing import Literal

ListOrdersIsOrderVerified = Literal[0, 1]

LIST_ORDERS_IS_ORDER_VERIFIED_VALUES: set[ListOrdersIsOrderVerified] = { 0, 1,  }

def check_list_orders_is_order_verified(value: int) -> ListOrdersIsOrderVerified:
    if value in LIST_ORDERS_IS_ORDER_VERIFIED_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ORDERS_IS_ORDER_VERIFIED_VALUES!r}")
