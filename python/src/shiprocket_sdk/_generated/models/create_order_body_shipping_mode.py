from typing import Literal

CreateOrderBodyShippingMode = Literal['express', 'surface']

CREATE_ORDER_BODY_SHIPPING_MODE_VALUES: set[CreateOrderBodyShippingMode] = { 'express', 'surface',  }

def check_create_order_body_shipping_mode(value: str) -> CreateOrderBodyShippingMode:
    if value in CREATE_ORDER_BODY_SHIPPING_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ORDER_BODY_SHIPPING_MODE_VALUES!r}")
