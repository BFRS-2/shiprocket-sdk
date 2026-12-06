from typing import Literal

CreateOrderBodyTermsOfInvoice = Literal['CIF', 'DDP', 'DDU', 'FOB']

CREATE_ORDER_BODY_TERMS_OF_INVOICE_VALUES: set[CreateOrderBodyTermsOfInvoice] = { 'CIF', 'DDP', 'DDU', 'FOB',  }

def check_create_order_body_terms_of_invoice(value: str) -> CreateOrderBodyTermsOfInvoice:
    if value in CREATE_ORDER_BODY_TERMS_OF_INVOICE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ORDER_BODY_TERMS_OF_INVOICE_VALUES!r}")
