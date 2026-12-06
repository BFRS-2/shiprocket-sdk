from typing import Literal

CheckServiceabilityMode = Literal['AIR', 'SURFACE']

CHECK_SERVICEABILITY_MODE_VALUES: set[CheckServiceabilityMode] = { 'AIR', 'SURFACE',  }

def check_check_serviceability_mode(value: str) -> CheckServiceabilityMode:
    if value in CHECK_SERVICEABILITY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECK_SERVICEABILITY_MODE_VALUES!r}")
