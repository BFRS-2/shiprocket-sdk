from typing import Literal

TrackOrderResponse200ItemTrackingDataTrackStatus = Literal[1]

TRACK_ORDER_RESPONSE_200_ITEM_TRACKING_DATA_TRACK_STATUS_VALUES: set[TrackOrderResponse200ItemTrackingDataTrackStatus] = { 1,  }

def check_track_order_response_200_item_tracking_data_track_status(value: int) -> TrackOrderResponse200ItemTrackingDataTrackStatus:
    if value in TRACK_ORDER_RESPONSE_200_ITEM_TRACKING_DATA_TRACK_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACK_ORDER_RESPONSE_200_ITEM_TRACKING_DATA_TRACK_STATUS_VALUES!r}")
