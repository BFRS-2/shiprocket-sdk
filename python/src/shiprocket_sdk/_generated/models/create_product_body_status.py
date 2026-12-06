from typing import Literal

CreateProductBodyStatus = Literal[0, 1]

CREATE_PRODUCT_BODY_STATUS_VALUES: set[CreateProductBodyStatus] = { 0, 1,  }

def check_create_product_body_status(value: int) -> CreateProductBodyStatus:
    if value in CREATE_PRODUCT_BODY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_PRODUCT_BODY_STATUS_VALUES!r}")
