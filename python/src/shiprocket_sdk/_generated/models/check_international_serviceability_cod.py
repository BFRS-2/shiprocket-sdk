from typing import Literal

CheckInternationalServiceabilityCod = Literal[0, 1]

CHECK_INTERNATIONAL_SERVICEABILITY_COD_VALUES: set[CheckInternationalServiceabilityCod] = { 0, 1,  }

def check_check_international_serviceability_cod(value: int) -> CheckInternationalServiceabilityCod:
    if value in CHECK_INTERNATIONAL_SERVICEABILITY_COD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECK_INTERNATIONAL_SERVICEABILITY_COD_VALUES!r}")
