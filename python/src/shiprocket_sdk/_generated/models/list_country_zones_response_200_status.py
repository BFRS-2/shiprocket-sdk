from typing import Literal

ListCountryZonesResponse200Status = Literal[200]

LIST_COUNTRY_ZONES_RESPONSE_200_STATUS_VALUES: set[ListCountryZonesResponse200Status] = { 200,  }

def check_list_country_zones_response_200_status(value: int) -> ListCountryZonesResponse200Status:
    if value in LIST_COUNTRY_ZONES_RESPONSE_200_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COUNTRY_ZONES_RESPONSE_200_STATUS_VALUES!r}")
