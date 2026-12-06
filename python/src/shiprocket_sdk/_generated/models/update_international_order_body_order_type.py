from typing import Literal

UpdateInternationalOrderBodyOrderType = Literal['', '0', '1', 'ESSENTIALS', 'NON ESSENTIALS']

UPDATE_INTERNATIONAL_ORDER_BODY_ORDER_TYPE_VALUES: set[UpdateInternationalOrderBodyOrderType] = { '', '0', '1', 'ESSENTIALS', 'NON ESSENTIALS',  }

def check_update_international_order_body_order_type(value: str) -> UpdateInternationalOrderBodyOrderType:
    if value in UPDATE_INTERNATIONAL_ORDER_BODY_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_INTERNATIONAL_ORDER_BODY_ORDER_TYPE_VALUES!r}")
