from typing import Literal

ListReturnOrdersQcOrder = Literal[1, 2]

LIST_RETURN_ORDERS_QC_ORDER_VALUES: set[ListReturnOrdersQcOrder] = { 1, 2,  }

def check_list_return_orders_qc_order(value: int) -> ListReturnOrdersQcOrder:
    if value in LIST_RETURN_ORDERS_QC_ORDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_RETURN_ORDERS_QC_ORDER_VALUES!r}")
