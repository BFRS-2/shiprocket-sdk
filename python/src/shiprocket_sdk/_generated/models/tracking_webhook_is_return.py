from typing import Literal

TrackingWebhookIsReturn = Literal[0, 1]

TRACKING_WEBHOOK_IS_RETURN_VALUES: set[TrackingWebhookIsReturn] = { 0, 1,  }

def check_tracking_webhook_is_return(value: int) -> TrackingWebhookIsReturn:
    if value in TRACKING_WEBHOOK_IS_RETURN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACKING_WEBHOOK_IS_RETURN_VALUES!r}")
