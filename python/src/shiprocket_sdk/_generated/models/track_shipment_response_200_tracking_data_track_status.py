from typing import Literal

TrackShipmentResponse200TrackingDataTrackStatus = Literal[0, 1]

TRACK_SHIPMENT_RESPONSE_200_TRACKING_DATA_TRACK_STATUS_VALUES: set[TrackShipmentResponse200TrackingDataTrackStatus] = { 0, 1,  }

def check_track_shipment_response_200_tracking_data_track_status(value: int) -> TrackShipmentResponse200TrackingDataTrackStatus:
    if value in TRACK_SHIPMENT_RESPONSE_200_TRACKING_DATA_TRACK_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACK_SHIPMENT_RESPONSE_200_TRACKING_DATA_TRACK_STATUS_VALUES!r}")
