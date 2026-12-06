from typing import Literal

CreateManifestResponse200Status = Literal[0, 1]

CREATE_MANIFEST_RESPONSE_200_STATUS_VALUES: set[CreateManifestResponse200Status] = { 0, 1,  }

def check_create_manifest_response_200_status(value: int) -> CreateManifestResponse200Status:
    if value in CREATE_MANIFEST_RESPONSE_200_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_MANIFEST_RESPONSE_200_STATUS_VALUES!r}")
