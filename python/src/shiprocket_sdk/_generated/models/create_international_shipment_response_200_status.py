from typing import Literal

CreateInternationalShipmentResponse200Status = Literal[0, 1]

CREATE_INTERNATIONAL_SHIPMENT_RESPONSE_200_STATUS_VALUES: set[CreateInternationalShipmentResponse200Status] = { 0, 1,  }

def check_create_international_shipment_response_200_status(value: int) -> CreateInternationalShipmentResponse200Status:
    if value in CREATE_INTERNATIONAL_SHIPMENT_RESPONSE_200_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_INTERNATIONAL_SHIPMENT_RESPONSE_200_STATUS_VALUES!r}")
