from typing import Literal

ErrorMapChannelProduct400Message = Literal['400 Bad Request', 'Listing already mapped', 'Listing ID not found', 'Product ID not found']

ERROR_MAP_CHANNEL_PRODUCT_400_MESSAGE_VALUES: set[ErrorMapChannelProduct400Message] = { '400 Bad Request', 'Listing already mapped', 'Listing ID not found', 'Product ID not found',  }

def check_error_map_channel_product_400_message(value: str) -> ErrorMapChannelProduct400Message:
    if value in ERROR_MAP_CHANNEL_PRODUCT_400_MESSAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_MAP_CHANNEL_PRODUCT_400_MESSAGE_VALUES!r}")
