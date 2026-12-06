from typing import Literal

ShipmentTrackPod = Literal['Available', 'Not Available']

SHIPMENT_TRACK_POD_VALUES: set[ShipmentTrackPod] = { 'Available', 'Not Available',  }

def check_shipment_track_pod(value: str) -> ShipmentTrackPod:
    if value in SHIPMENT_TRACK_POD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SHIPMENT_TRACK_POD_VALUES!r}")
