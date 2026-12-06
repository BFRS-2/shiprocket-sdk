from typing import Literal

UpdateInternationalOrderBodyPurposeOfShipment = Literal[0, 1, 2, 3, 4, 5, 6, 7]

UPDATE_INTERNATIONAL_ORDER_BODY_PURPOSE_OF_SHIPMENT_VALUES: set[UpdateInternationalOrderBodyPurposeOfShipment] = { 0, 1, 2, 3, 4, 5, 6, 7,  }

def check_update_international_order_body_purpose_of_shipment(value: int) -> UpdateInternationalOrderBodyPurposeOfShipment:
    if value in UPDATE_INTERNATIONAL_ORDER_BODY_PURPOSE_OF_SHIPMENT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_INTERNATIONAL_ORDER_BODY_PURPOSE_OF_SHIPMENT_VALUES!r}")
