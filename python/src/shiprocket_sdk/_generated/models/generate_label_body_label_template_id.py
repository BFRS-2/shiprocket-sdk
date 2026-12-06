from typing import Literal

GenerateLabelBodyLabelTemplateId = Literal[1, 2, 3]

GENERATE_LABEL_BODY_LABEL_TEMPLATE_ID_VALUES: set[GenerateLabelBodyLabelTemplateId] = { 1, 2, 3,  }

def check_generate_label_body_label_template_id(value: int) -> GenerateLabelBodyLabelTemplateId:
    if value in GENERATE_LABEL_BODY_LABEL_TEMPLATE_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GENERATE_LABEL_BODY_LABEL_TEMPLATE_ID_VALUES!r}")
