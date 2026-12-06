from typing import Literal

ProductIsCombo = Literal[0, 1]

PRODUCT_IS_COMBO_VALUES: set[ProductIsCombo] = { 0, 1,  }

def check_product_is_combo(value: int) -> ProductIsCombo:
    if value in PRODUCT_IS_COMBO_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_IS_COMBO_VALUES!r}")
