from typing import Literal

SubmitInternationalKycBodyDocumentsItemAttachmentItemExtension = Literal['jpeg', 'jpg', 'pdf']

SUBMIT_INTERNATIONAL_KYC_BODY_DOCUMENTS_ITEM_ATTACHMENT_ITEM_EXTENSION_VALUES: set[SubmitInternationalKycBodyDocumentsItemAttachmentItemExtension] = { 'jpeg', 'jpg', 'pdf',  }

def check_submit_international_kyc_body_documents_item_attachment_item_extension(value: str) -> SubmitInternationalKycBodyDocumentsItemAttachmentItemExtension:
    if value in SUBMIT_INTERNATIONAL_KYC_BODY_DOCUMENTS_ITEM_ATTACHMENT_ITEM_EXTENSION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUBMIT_INTERNATIONAL_KYC_BODY_DOCUMENTS_ITEM_ATTACHMENT_ITEM_EXTENSION_VALUES!r}")
