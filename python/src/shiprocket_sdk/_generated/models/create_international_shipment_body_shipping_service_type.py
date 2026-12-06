from typing import Literal

CreateInternationalShipmentBodyShippingServiceType = Literal['EXPRESS', 'HL', 'NDD', 'SD', 'SDD', 'STD', 'TDD']

CREATE_INTERNATIONAL_SHIPMENT_BODY_SHIPPING_SERVICE_TYPE_VALUES: set[CreateInternationalShipmentBodyShippingServiceType] = { 'EXPRESS', 'HL', 'NDD', 'SD', 'SDD', 'STD', 'TDD',  }

def check_create_international_shipment_body_shipping_service_type(value: str) -> CreateInternationalShipmentBodyShippingServiceType:
    if value in CREATE_INTERNATIONAL_SHIPMENT_BODY_SHIPPING_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_INTERNATIONAL_SHIPMENT_BODY_SHIPPING_SERVICE_TYPE_VALUES!r}")
