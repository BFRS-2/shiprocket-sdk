from typing import Literal

TrackingWebhookPod = Literal['Available', 'Not Available']

TRACKING_WEBHOOK_POD_VALUES: set[TrackingWebhookPod] = { 'Available', 'Not Available',  }

def check_tracking_webhook_pod(value: str) -> TrackingWebhookPod:
    if value in TRACKING_WEBHOOK_POD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRACKING_WEBHOOK_POD_VALUES!r}")
