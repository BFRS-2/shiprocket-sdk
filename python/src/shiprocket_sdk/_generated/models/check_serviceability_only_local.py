from typing import Literal

CheckServiceabilityOnlyLocal = Literal[0, 1]

CHECK_SERVICEABILITY_ONLY_LOCAL_VALUES: set[CheckServiceabilityOnlyLocal] = { 0, 1,  }

def check_check_serviceability_only_local(value: int) -> CheckServiceabilityOnlyLocal:
    if value in CHECK_SERVICEABILITY_ONLY_LOCAL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECK_SERVICEABILITY_ONLY_LOCAL_VALUES!r}")
