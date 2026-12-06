from typing import Literal

UpdateBlockedPincodesBodyAction = Literal['block', 'unblock']

UPDATE_BLOCKED_PINCODES_BODY_ACTION_VALUES: set[UpdateBlockedPincodesBodyAction] = { 'block', 'unblock',  }

def check_update_blocked_pincodes_body_action(value: str) -> UpdateBlockedPincodesBodyAction:
    if value in UPDATE_BLOCKED_PINCODES_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_BLOCKED_PINCODES_BODY_ACTION_VALUES!r}")
