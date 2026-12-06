from typing import Literal

ErrorUpdateBlockedPincodes401Message = Literal['company_id missing from token']

ERROR_UPDATE_BLOCKED_PINCODES_401_MESSAGE_VALUES: set[ErrorUpdateBlockedPincodes401Message] = { 'company_id missing from token',  }

def check_error_update_blocked_pincodes_401_message(value: str) -> ErrorUpdateBlockedPincodes401Message:
    if value in ERROR_UPDATE_BLOCKED_PINCODES_401_MESSAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_UPDATE_BLOCKED_PINCODES_401_MESSAGE_VALUES!r}")
