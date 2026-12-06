from typing import Literal

CreateCustomChannelResponse200Status = Literal[1]

CREATE_CUSTOM_CHANNEL_RESPONSE_200_STATUS_VALUES: set[CreateCustomChannelResponse200Status] = { 1,  }

def check_create_custom_channel_response_200_status(value: int) -> CreateCustomChannelResponse200Status:
    if value in CREATE_CUSTOM_CHANNEL_RESPONSE_200_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CUSTOM_CHANNEL_RESPONSE_200_STATUS_VALUES!r}")
