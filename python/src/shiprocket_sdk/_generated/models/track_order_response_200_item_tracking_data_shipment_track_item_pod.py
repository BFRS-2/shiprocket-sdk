from typing import Literal

TrackOrderResponse200ItemTrackingDataShipmentTrackItemPod = Literal['Available', 'Not Available']

TRACK_ORDER_RESPONSE_200_ITEM_TRACKING_DATA_SHIPMENT_TRACK_ITEM_POD_VALUES: set[TrackOrderResponse200ItemTrackingDataShipmentTrackItemPod] = { 'Available', 'Not Available',  }

def check_track_order_response_200_item_tracking_data_shipment_track_item_pod(value: str) -> TrackOrderResponse200ItemTrackingDataShipmentTrackItemPod:
    if value in TRACK_ORDER_RESPONSE_200_ITEM_TRACKING_DATA_SHIPMENT_TRACK_ITEM_POD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACK_ORDER_RESPONSE_200_ITEM_TRACKING_DATA_SHIPMENT_TRACK_ITEM_POD_VALUES!r}")
