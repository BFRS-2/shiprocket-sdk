from typing import Literal

ErrorUpdateBlockedPincodes500Message = Literal['failed to update blocked pincodes']

ERROR_UPDATE_BLOCKED_PINCODES_500_MESSAGE_VALUES: set[ErrorUpdateBlockedPincodes500Message] = { 'failed to update blocked pincodes',  }

def check_error_update_blocked_pincodes_500_message(value: str) -> ErrorUpdateBlockedPincodes500Message:
    if value in ERROR_UPDATE_BLOCKED_PINCODES_500_MESSAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_UPDATE_BLOCKED_PINCODES_500_MESSAGE_VALUES!r}")
