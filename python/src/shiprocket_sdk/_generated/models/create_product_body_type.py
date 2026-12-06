from typing import Literal

CreateProductBodyType = Literal['Combo', 'Single']

CREATE_PRODUCT_BODY_TYPE_VALUES: set[CreateProductBodyType] = { 'Combo', 'Single',  }

def check_create_product_body_type(value: str) -> CreateProductBodyType:
    if value in CREATE_PRODUCT_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_PRODUCT_BODY_TYPE_VALUES!r}")
