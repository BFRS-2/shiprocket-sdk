from typing import Literal

RequestPickupResponse200SmartReassignmentStatus = Literal[0, 1]

REQUEST_PICKUP_RESPONSE_200_SMART_REASSIGNMENT_STATUS_VALUES: set[RequestPickupResponse200SmartReassignmentStatus] = { 0, 1,  }

def check_request_pickup_response_200_smart_reassignment_status(value: int) -> RequestPickupResponse200SmartReassignmentStatus:
    if value in REQUEST_PICKUP_RESPONSE_200_SMART_REASSIGNMENT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REQUEST_PICKUP_RESPONSE_200_SMART_REASSIGNMENT_STATUS_VALUES!r}")
