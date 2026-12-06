from typing import Literal

GetImportResultsResponse200DataStatus = Literal['0', '1', '2', '3']

GET_IMPORT_RESULTS_RESPONSE_200_DATA_STATUS_VALUES: set[GetImportResultsResponse200DataStatus] = { '0', '1', '2', '3',  }

def check_get_import_results_response_200_data_status(value: str) -> GetImportResultsResponse200DataStatus:
    if value in GET_IMPORT_RESULTS_RESPONSE_200_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_IMPORT_RESULTS_RESPONSE_200_DATA_STATUS_VALUES!r}")
