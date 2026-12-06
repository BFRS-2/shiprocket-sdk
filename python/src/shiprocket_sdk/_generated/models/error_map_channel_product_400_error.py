from typing import Literal

ErrorMapChannelProduct400Error = Literal['token_not_provided']

ERROR_MAP_CHANNEL_PRODUCT_400_ERROR_VALUES: set[ErrorMapChannelProduct400Error] = { 'token_not_provided',  }

def check_error_map_channel_product_400_error(value: str) -> ErrorMapChannelProduct400Error:
    if value in ERROR_MAP_CHANNEL_PRODUCT_400_ERROR_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_MAP_CHANNEL_PRODUCT_400_ERROR_VALUES!r}")
