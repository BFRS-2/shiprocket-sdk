from typing import Literal

ErrorCreateForwardShipment422StatusCode = Literal[422]

ERROR_CREATE_FORWARD_SHIPMENT_422_STATUS_CODE_VALUES: set[ErrorCreateForwardShipment422StatusCode] = { 422,  }

def check_error_create_forward_shipment_422_status_code(value: int) -> ErrorCreateForwardShipment422StatusCode:
    if value in ERROR_CREATE_FORWARD_SHIPMENT_422_STATUS_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_CREATE_FORWARD_SHIPMENT_422_STATUS_CODE_VALUES!r}")
