from typing import Literal

TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItemPod = Literal['Available', 'Not Available']

TRACK_AWBS_RESPONSE_200_ADDITIONAL_PROPERTY_TRACKING_DATA_SHIPMENT_TRACK_ITEM_POD_VALUES: set[TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItemPod] = { 'Available', 'Not Available',  }

def check_track_awbs_response_200_additional_property_tracking_data_shipment_track_item_pod(value: str) -> TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItemPod:
    if value in TRACK_AWBS_RESPONSE_200_ADDITIONAL_PROPERTY_TRACKING_DATA_SHIPMENT_TRACK_ITEM_POD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACK_AWBS_RESPONSE_200_ADDITIONAL_PROPERTY_TRACKING_DATA_SHIPMENT_TRACK_ITEM_POD_VALUES!r}")
