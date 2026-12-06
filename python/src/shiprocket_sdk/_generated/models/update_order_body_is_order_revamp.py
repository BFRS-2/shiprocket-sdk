from typing import Literal

UpdateOrderBodyIsOrderRevamp = Literal[0, 1]

UPDATE_ORDER_BODY_IS_ORDER_REVAMP_VALUES: set[UpdateOrderBodyIsOrderRevamp] = { 0, 1,  }

def check_update_order_body_is_order_revamp(value: int) -> UpdateOrderBodyIsOrderRevamp:
    if value in UPDATE_ORDER_BODY_IS_ORDER_REVAMP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_ORDER_BODY_IS_ORDER_REVAMP_VALUES!r}")
