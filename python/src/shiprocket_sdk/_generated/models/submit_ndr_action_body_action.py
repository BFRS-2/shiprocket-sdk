from typing import Literal

SubmitNdrActionBodyAction = Literal['fake-attempt', 're-attempt', 'return']

SUBMIT_NDR_ACTION_BODY_ACTION_VALUES: set[SubmitNdrActionBodyAction] = { 'fake-attempt', 're-attempt', 'return',  }

def check_submit_ndr_action_body_action(value: str) -> SubmitNdrActionBodyAction:
    if value in SUBMIT_NDR_ACTION_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUBMIT_NDR_ACTION_BODY_ACTION_VALUES!r}")
