from typing import Literal

CreateReturnShipmentResponse200Status = Literal[0, 1]

CREATE_RETURN_SHIPMENT_RESPONSE_200_STATUS_VALUES: set[CreateReturnShipmentResponse200Status] = { 0, 1,  }

def check_create_return_shipment_response_200_status(value: int) -> CreateReturnShipmentResponse200Status:
    if value in CREATE_RETURN_SHIPMENT_RESPONSE_200_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_RETURN_SHIPMENT_RESPONSE_200_STATUS_VALUES!r}")
