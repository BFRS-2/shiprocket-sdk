from typing import Literal

UpdateOrderBodyOrderType = Literal['', '0', '1', 'ESSENTIALS', 'NON ESSENTIALS']

UPDATE_ORDER_BODY_ORDER_TYPE_VALUES: set[UpdateOrderBodyOrderType] = { '', '0', '1', 'ESSENTIALS', 'NON ESSENTIALS',  }

def check_update_order_body_order_type(value: str) -> UpdateOrderBodyOrderType:
    if value in UPDATE_ORDER_BODY_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_ORDER_BODY_ORDER_TYPE_VALUES!r}")
