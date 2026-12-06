from typing import Literal

GetNdrShipmentResponse200Message = Literal['Invalid AWB']

GET_NDR_SHIPMENT_RESPONSE_200_MESSAGE_VALUES: set[GetNdrShipmentResponse200Message] = { 'Invalid AWB',  }

def check_get_ndr_shipment_response_200_message(value: str) -> GetNdrShipmentResponse200Message:
    if value in GET_NDR_SHIPMENT_RESPONSE_200_MESSAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_NDR_SHIPMENT_RESPONSE_200_MESSAGE_VALUES!r}")
