from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.error_add_international_bank_details_422_errors import ErrorAddInternationalBankDetails422Errors





T = TypeVar("T", bound="ErrorAddInternationalBankDetails422")



@_attrs_define
class ErrorAddInternationalBankDetails422:
    """ 
        Attributes:
            message (str | Unset): Always 'Add Bank Account Failed'.
            errors (ErrorAddInternationalBankDetails422Errors | Unset): Custom messages: bank_account_number.regex => 'The
                bank account number must be between 9 and 18 digits.'; beneficiary_name.regex => 'The field must contain only
                alphabets and spaces with a length between 3 and 25 characters'; bank_account_type closure => 'The
                bank_account_type must be either "saving" or "current".'
            status_code (int | Unset): Always 422.
            success (bool | Unset): Always false.
     """

    message: str | Unset = UNSET
    errors: ErrorAddInternationalBankDetails422Errors | Unset = UNSET
    status_code: int | Unset = UNSET
    success: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_add_international_bank_details_422_errors import ErrorAddInternationalBankDetails422Errors # noqa: PLC0415
        message = self.message

        errors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors.to_dict()

        status_code = self.status_code

        success = self.success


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
        if success is not UNSET:
            field_dict["success"] = success

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_add_international_bank_details_422_errors import ErrorAddInternationalBankDetails422Errors # noqa: PLC0415
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        _errors = d.pop("errors", UNSET)
        errors: ErrorAddInternationalBankDetails422Errors | Unset
        if isinstance(_errors,  Unset):
            errors = UNSET
        else:
            errors = ErrorAddInternationalBankDetails422Errors.from_dict(_errors)




        status_code = d.pop("status_code", UNSET)

        success = d.pop("success", UNSET)

        error_add_international_bank_details_422 = cls(
            message=message,
            errors=errors,
            status_code=status_code,
            success=success,
        )


        error_add_international_bank_details_422.additional_properties = d
        return error_add_international_bank_details_422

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
