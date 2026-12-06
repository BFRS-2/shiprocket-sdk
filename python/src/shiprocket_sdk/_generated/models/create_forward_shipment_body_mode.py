from typing import Literal

CreateForwardShipmentBodyMode = Literal['AIR', 'SURFACE']

CREATE_FORWARD_SHIPMENT_BODY_MODE_VALUES: set[CreateForwardShipmentBodyMode] = { 'AIR', 'SURFACE',  }

def check_create_forward_shipment_body_mode(value: str) -> CreateForwardShipmentBodyMode:
    if value in CREATE_FORWARD_SHIPMENT_BODY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_FORWARD_SHIPMENT_BODY_MODE_VALUES!r}")
