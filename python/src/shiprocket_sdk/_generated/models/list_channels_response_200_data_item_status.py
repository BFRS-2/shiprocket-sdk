from typing import Literal

ListChannelsResponse200DataItemStatus = Literal['Active', 'Inactive', 'Incomplete']

LIST_CHANNELS_RESPONSE_200_DATA_ITEM_STATUS_VALUES: set[ListChannelsResponse200DataItemStatus] = { 'Active', 'Inactive', 'Incomplete',  }

def check_list_channels_response_200_data_item_status(value: str) -> ListChannelsResponse200DataItemStatus:
    if value in LIST_CHANNELS_RESPONSE_200_DATA_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CHANNELS_RESPONSE_200_DATA_ITEM_STATUS_VALUES!r}")
