from typing import Literal

UpdateBlockedPincodesResponse200Message = Literal['Pincodes Uploaded successfully', 'record updated successfully']

UPDATE_BLOCKED_PINCODES_RESPONSE_200_MESSAGE_VALUES: set[UpdateBlockedPincodesResponse200Message] = { 'Pincodes Uploaded successfully', 'record updated successfully',  }

def check_update_blocked_pincodes_response_200_message(value: str) -> UpdateBlockedPincodesResponse200Message:
    if value in UPDATE_BLOCKED_PINCODES_RESPONSE_200_MESSAGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_BLOCKED_PINCODES_RESPONSE_200_MESSAGE_VALUES!r}")
