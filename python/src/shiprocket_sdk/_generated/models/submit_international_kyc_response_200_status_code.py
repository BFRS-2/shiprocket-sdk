from typing import Literal

SubmitInternationalKycResponse200StatusCode = Literal[200, 422]

SUBMIT_INTERNATIONAL_KYC_RESPONSE_200_STATUS_CODE_VALUES: set[SubmitInternationalKycResponse200StatusCode] = { 200, 422,  }

def check_submit_international_kyc_response_200_status_code(value: int) -> SubmitInternationalKycResponse200StatusCode:
    if value in SUBMIT_INTERNATIONAL_KYC_RESPONSE_200_STATUS_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUBMIT_INTERNATIONAL_KYC_RESPONSE_200_STATUS_CODE_VALUES!r}")
