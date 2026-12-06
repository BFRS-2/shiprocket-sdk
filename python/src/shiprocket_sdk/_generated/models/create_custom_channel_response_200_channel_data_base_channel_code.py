from typing import Literal

CreateCustomChannelResponse200ChannelDataBaseChannelCode = Literal['CS']

CREATE_CUSTOM_CHANNEL_RESPONSE_200_CHANNEL_DATA_BASE_CHANNEL_CODE_VALUES: set[CreateCustomChannelResponse200ChannelDataBaseChannelCode] = { 'CS',  }

def check_create_custom_channel_response_200_channel_data_base_channel_code(value: str) -> CreateCustomChannelResponse200ChannelDataBaseChannelCode:
    if value in CREATE_CUSTOM_CHANNEL_RESPONSE_200_CHANNEL_DATA_BASE_CHANNEL_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CUSTOM_CHANNEL_RESPONSE_200_CHANNEL_DATA_BASE_CHANNEL_CODE_VALUES!r}")
