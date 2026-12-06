from typing import Literal

RequestPickupBodyShipNowSingleClick = Literal[0, 1]

REQUEST_PICKUP_BODY_SHIP_NOW_SINGLE_CLICK_VALUES: set[RequestPickupBodyShipNowSingleClick] = { 0, 1,  }

def check_request_pickup_body_ship_now_single_click(value: int) -> RequestPickupBodyShipNowSingleClick:
    if value in REQUEST_PICKUP_BODY_SHIP_NOW_SINGLE_CLICK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REQUEST_PICKUP_BODY_SHIP_NOW_SINGLE_CLICK_VALUES!r}")
