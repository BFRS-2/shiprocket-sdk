from typing import Literal

CreateOrderBodyOrderType = Literal['0', '1', 'ESSENTIALS', 'NON ESSENTIALS']

CREATE_ORDER_BODY_ORDER_TYPE_VALUES: set[CreateOrderBodyOrderType] = { '0', '1', 'ESSENTIALS', 'NON ESSENTIALS',  }

def check_create_order_body_order_type(value: str) -> CreateOrderBodyOrderType:
    if value in CREATE_ORDER_BODY_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ORDER_BODY_ORDER_TYPE_VALUES!r}")
