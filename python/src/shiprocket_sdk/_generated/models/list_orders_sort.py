from typing import Literal

ListOrdersSort = Literal['ASC', 'DESC']

LIST_ORDERS_SORT_VALUES: set[ListOrdersSort] = { 'ASC', 'DESC',  }

def check_list_orders_sort(value: str) -> ListOrdersSort:
    if value in LIST_ORDERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ORDERS_SORT_VALUES!r}")
