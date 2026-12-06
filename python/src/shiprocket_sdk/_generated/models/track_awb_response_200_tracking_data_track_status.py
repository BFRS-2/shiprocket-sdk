from typing import Literal

TrackAwbResponse200TrackingDataTrackStatus = Literal[0, 1]

TRACK_AWB_RESPONSE_200_TRACKING_DATA_TRACK_STATUS_VALUES: set[TrackAwbResponse200TrackingDataTrackStatus] = { 0, 1,  }

def check_track_awb_response_200_tracking_data_track_status(value: int) -> TrackAwbResponse200TrackingDataTrackStatus:
    if value in TRACK_AWB_RESPONSE_200_TRACKING_DATA_TRACK_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACK_AWB_RESPONSE_200_TRACKING_DATA_TRACK_STATUS_VALUES!r}")
