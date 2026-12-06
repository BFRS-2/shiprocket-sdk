from typing import Literal

CreateForwardShipmentResponse200Status = Literal[0, 1]

CREATE_FORWARD_SHIPMENT_RESPONSE_200_STATUS_VALUES: set[CreateForwardShipmentResponse200Status] = { 0, 1,  }

def check_create_forward_shipment_response_200_status(value: int) -> CreateForwardShipmentResponse200Status:
    if value in CREATE_FORWARD_SHIPMENT_RESPONSE_200_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_FORWARD_SHIPMENT_RESPONSE_200_STATUS_VALUES!r}")
