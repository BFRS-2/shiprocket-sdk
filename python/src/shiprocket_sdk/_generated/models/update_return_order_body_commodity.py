from typing import Literal

UpdateReturnOrderBodyCommodity = Literal['false', 'no', 'true', 'yes']

UPDATE_RETURN_ORDER_BODY_COMMODITY_VALUES: set[UpdateReturnOrderBodyCommodity] = { 'false', 'no', 'true', 'yes',  }

def check_update_return_order_body_commodity(value: str) -> UpdateReturnOrderBodyCommodity:
    if value in UPDATE_RETURN_ORDER_BODY_COMMODITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RETURN_ORDER_BODY_COMMODITY_VALUES!r}")
