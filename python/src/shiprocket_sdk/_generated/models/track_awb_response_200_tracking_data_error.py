from typing import Literal

TrackAwbResponse200TrackingDataError = Literal['Aahh! There is no activities found in our DB. Please have some patience it will be updated soon.', 'Ohh! AWB has been cancelled.']

TRACK_AWB_RESPONSE_200_TRACKING_DATA_ERROR_VALUES: set[TrackAwbResponse200TrackingDataError] = { 'Aahh! There is no activities found in our DB. Please have some patience it will be updated soon.', 'Ohh! AWB has been cancelled.',  }

def check_track_awb_response_200_tracking_data_error(value: str) -> TrackAwbResponse200TrackingDataError:
    if value in TRACK_AWB_RESPONSE_200_TRACKING_DATA_ERROR_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACK_AWB_RESPONSE_200_TRACKING_DATA_ERROR_VALUES!r}")
