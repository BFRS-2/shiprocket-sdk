from typing import Literal

ErrorGetProduct400Message = Literal['This product is either inactive or does not exist', 'token_not_provided']

ERROR_GET_PRODUCT_400_MESSAGE_VALUES: set[ErrorGetProduct400Message] = { 'This product is either inactive or does not exist', 'token_not_provided',  }

def check_error_get_product_400_message(value: str) -> ErrorGetProduct400Message:
    if value in ERROR_GET_PRODUCT_400_MESSAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_GET_PRODUCT_400_MESSAGE_VALUES!r}")
