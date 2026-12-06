from typing import Literal

PrintManifestBodyPdfFormat = Literal['new', 'old']

PRINT_MANIFEST_BODY_PDF_FORMAT_VALUES: set[PrintManifestBodyPdfFormat] = { 'new', 'old',  }

def check_print_manifest_body_pdf_format(value: str) -> PrintManifestBodyPdfFormat:
    if value in PRINT_MANIFEST_BODY_PDF_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRINT_MANIFEST_BODY_PDF_FORMAT_VALUES!r}")
