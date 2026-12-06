from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.error_submit_international_kyc_422_errors_type_0 import ErrorSubmitInternationalKyc422ErrorsType0





T = TypeVar("T", bound="ErrorSubmitInternationalKyc422")



@_attrs_define
class ErrorSubmitInternationalKyc422:
    """ 
        Attributes:
            message (str | Unset): First validation error message, e.g. 'Please provide document file in base64 format for
                pdf'.
            errors (ErrorSubmitInternationalKyc422ErrorsType0 | str | Unset): Field-keyed validation errors
                (organization_type, documents, documents.*.document_name, documents.*.attachment.*.file,
                documents.*.attachment.*.extension, ip_address).
            status_code (int | Unset):
     """

    message: str | Unset = UNSET
    errors: ErrorSubmitInternationalKyc422ErrorsType0 | str | Unset = UNSET
    status_code: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_submit_international_kyc_422_errors_type_0 import ErrorSubmitInternationalKyc422ErrorsType0 # noqa: PLC0415
        message = self.message

        errors: dict[str, Any] | str | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, ErrorSubmitInternationalKyc422ErrorsType0):
            errors = self.errors.to_dict()
        else:
            errors = self.errors

        status_code = self.status_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message is not UNSET:
            field_dict["message"] = message
        if errors is not UNSET:
            field_dict["errors"] = errors
        if status_code is not UNSET:
            field_dict["status_code"] = status_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_submit_international_kyc_422_errors_type_0 import ErrorSubmitInternationalKyc422ErrorsType0 # noqa: PLC0415
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        def _parse_errors(data: object) -> ErrorSubmitInternationalKyc422ErrorsType0 | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                errors_type_0 = ErrorSubmitInternationalKyc422ErrorsType0.from_dict(data)



                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ErrorSubmitInternationalKyc422ErrorsType0 | str | Unset, data)

        errors = _parse_errors(d.pop("errors", UNSET))


        status_code = d.pop("status_code", UNSET)

        error_submit_international_kyc_422 = cls(
            message=message,
            errors=errors,
            status_code=status_code,
        )


        error_submit_international_kyc_422.additional_properties = d
        return error_submit_international_kyc_422

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
