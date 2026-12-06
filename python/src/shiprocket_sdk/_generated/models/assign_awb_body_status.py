from typing import Literal

AssignAwbBodyStatus = Literal['reassign']

ASSIGN_AWB_BODY_STATUS_VALUES: set[AssignAwbBodyStatus] = { 'reassign',  }

def check_assign_awb_body_status(value: str) -> AssignAwbBodyStatus:
    if value in ASSIGN_AWB_BODY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ASSIGN_AWB_BODY_STATUS_VALUES!r}")
