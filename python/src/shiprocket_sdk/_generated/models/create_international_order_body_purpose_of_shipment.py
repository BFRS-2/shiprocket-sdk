from typing import Literal

CreateInternationalOrderBodyPurposeOfShipment = Literal[0, 1, 2, 3]

CREATE_INTERNATIONAL_ORDER_BODY_PURPOSE_OF_SHIPMENT_VALUES: set[CreateInternationalOrderBodyPurposeOfShipment] = { 0, 1, 2, 3,  }

def check_create_international_order_body_purpose_of_shipment(value: int) -> CreateInternationalOrderBodyPurposeOfShipment:
    if value in CREATE_INTERNATIONAL_ORDER_BODY_PURPOSE_OF_SHIPMENT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_INTERNATIONAL_ORDER_BODY_PURPOSE_OF_SHIPMENT_VALUES!r}")
