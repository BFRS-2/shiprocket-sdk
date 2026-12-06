from typing import Literal

CreateProductBodyImeiSerialnumber = Literal['IMEI', 'SerialNumber']

CREATE_PRODUCT_BODY_IMEI_SERIALNUMBER_VALUES: set[CreateProductBodyImeiSerialnumber] = { 'IMEI', 'SerialNumber',  }

def check_create_product_body_imei_serialnumber(value: str) -> CreateProductBodyImeiSerialnumber:
    if value in CREATE_PRODUCT_BODY_IMEI_SERIALNUMBER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_PRODUCT_BODY_IMEI_SERIALNUMBER_VALUES!r}")
