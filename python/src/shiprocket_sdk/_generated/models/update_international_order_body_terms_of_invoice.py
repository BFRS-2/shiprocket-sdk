from typing import Literal

UpdateInternationalOrderBodyTermsOfInvoice = Literal['CIF', 'DDP', 'DDU', 'FOB']

UPDATE_INTERNATIONAL_ORDER_BODY_TERMS_OF_INVOICE_VALUES: set[UpdateInternationalOrderBodyTermsOfInvoice] = { 'CIF', 'DDP', 'DDU', 'FOB',  }

def check_update_international_order_body_terms_of_invoice(value: str) -> UpdateInternationalOrderBodyTermsOfInvoice:
    if value in UPDATE_INTERNATIONAL_ORDER_BODY_TERMS_OF_INVOICE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_INTERNATIONAL_ORDER_BODY_TERMS_OF_INVOICE_VALUES!r}")
