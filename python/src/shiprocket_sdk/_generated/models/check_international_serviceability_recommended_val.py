from typing import Literal

CheckInternationalServiceabilityRecommendedVal = Literal[1, 2, 3, 4, 5, 6]

CHECK_INTERNATIONAL_SERVICEABILITY_RECOMMENDED_VAL_VALUES: set[CheckInternationalServiceabilityRecommendedVal] = { 1, 2, 3, 4, 5, 6,  }

def check_check_international_serviceability_recommended_val(value: int) -> CheckInternationalServiceabilityRecommendedVal:
    if value in CHECK_INTERNATIONAL_SERVICEABILITY_RECOMMENDED_VAL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECK_INTERNATIONAL_SERVICEABILITY_RECOMMENDED_VAL_VALUES!r}")
