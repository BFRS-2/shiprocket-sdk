from typing import Literal

UpdateReturnOrderBodyMies = Literal['false', 'no', 'true', 'yes']

UPDATE_RETURN_ORDER_BODY_MIES_VALUES: set[UpdateReturnOrderBodyMies] = { 'false', 'no', 'true', 'yes',  }

def check_update_return_order_body_mies(value: str) -> UpdateReturnOrderBodyMies:
    if value in UPDATE_RETURN_ORDER_BODY_MIES_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RETURN_ORDER_BODY_MIES_VALUES!r}")
