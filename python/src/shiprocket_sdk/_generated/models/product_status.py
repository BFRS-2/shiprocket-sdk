from typing import Literal

ProductStatus = Literal['ACTIVE', 'INACTIVE']

PRODUCT_STATUS_VALUES: set[ProductStatus] = { 'ACTIVE', 'INACTIVE',  }

def check_product_status(value: str) -> ProductStatus:
    if value in PRODUCT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_STATUS_VALUES!r}")
