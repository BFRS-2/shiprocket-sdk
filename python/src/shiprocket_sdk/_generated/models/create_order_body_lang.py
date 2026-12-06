from typing import Literal

CreateOrderBodyLang = Literal['en', 'hi']

CREATE_ORDER_BODY_LANG_VALUES: set[CreateOrderBodyLang] = { 'en', 'hi',  }

def check_create_order_body_lang(value: str) -> CreateOrderBodyLang:
    if value in CREATE_ORDER_BODY_LANG_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ORDER_BODY_LANG_VALUES!r}")
