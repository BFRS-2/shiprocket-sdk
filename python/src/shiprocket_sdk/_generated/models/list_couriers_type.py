from typing import Literal

ListCouriersType = Literal['active', 'all', 'inactive']

LIST_COURIERS_TYPE_VALUES: set[ListCouriersType] = { 'active', 'all', 'inactive',  }

def check_list_couriers_type(value: str) -> ListCouriersType:
    if value in LIST_COURIERS_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COURIERS_TYPE_VALUES!r}")
