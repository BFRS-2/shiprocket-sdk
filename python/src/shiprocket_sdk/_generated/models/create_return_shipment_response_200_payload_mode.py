from typing import Literal

CreateReturnShipmentResponse200PayloadMode = Literal['AIR', 'SURFACE']

CREATE_RETURN_SHIPMENT_RESPONSE_200_PAYLOAD_MODE_VALUES: set[CreateReturnShipmentResponse200PayloadMode] = { 'AIR', 'SURFACE',  }

def check_create_return_shipment_response_200_payload_mode(value: str) -> CreateReturnShipmentResponse200PayloadMode:
    if value in CREATE_RETURN_SHIPMENT_RESPONSE_200_PAYLOAD_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_RETURN_SHIPMENT_RESPONSE_200_PAYLOAD_MODE_VALUES!r}")
