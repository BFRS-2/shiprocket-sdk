from typing import Literal

AddInternationalBankDetailsBodyBankAccountType = Literal['current', 'saving']

ADD_INTERNATIONAL_BANK_DETAILS_BODY_BANK_ACCOUNT_TYPE_VALUES: set[AddInternationalBankDetailsBodyBankAccountType] = { 'current', 'saving',  }

def check_add_international_bank_details_body_bank_account_type(value: str) -> AddInternationalBankDetailsBodyBankAccountType:
    if value in ADD_INTERNATIONAL_BANK_DETAILS_BODY_BANK_ACCOUNT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ADD_INTERNATIONAL_BANK_DETAILS_BODY_BANK_ACCOUNT_TYPE_VALUES!r}")
