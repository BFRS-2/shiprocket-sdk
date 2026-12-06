from typing import Literal

CheckServiceabilityQcCheck = Literal[0, 1]

CHECK_SERVICEABILITY_QC_CHECK_VALUES: set[CheckServiceabilityQcCheck] = { 0, 1,  }

def check_check_serviceability_qc_check(value: int) -> CheckServiceabilityQcCheck:
    if value in CHECK_SERVICEABILITY_QC_CHECK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECK_SERVICEABILITY_QC_CHECK_VALUES!r}")
