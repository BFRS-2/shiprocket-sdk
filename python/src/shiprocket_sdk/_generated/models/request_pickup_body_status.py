from typing import Literal

RequestPickupBodyStatus = Literal['reassign', 'retry']

REQUEST_PICKUP_BODY_STATUS_VALUES: set[RequestPickupBodyStatus] = { 'reassign', 'retry',  }

def check_request_pickup_body_status(value: str) -> RequestPickupBodyStatus:
    if value in REQUEST_PICKUP_BODY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REQUEST_PICKUP_BODY_STATUS_VALUES!r}")
