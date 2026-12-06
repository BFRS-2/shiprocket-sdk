from typing import Literal

ListCountriesResponse200Status = Literal[200]

LIST_COUNTRIES_RESPONSE_200_STATUS_VALUES: set[ListCountriesResponse200Status] = { 200,  }

def check_list_countries_response_200_status(value: int) -> ListCountriesResponse200Status:
    if value in LIST_COUNTRIES_RESPONSE_200_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COUNTRIES_RESPONSE_200_STATUS_VALUES!r}")
