from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.error_update_international_order_400_errors import ErrorUpdateInternationalOrder400Errors





T = TypeVar("T", bound="ErrorUpdateInternationalOrder400")



@_attrs_define
class ErrorUpdateInternationalOrder400:
    """ 
        Attributes:
            message (str | Unset): Reason the update was rejected.
            status_code (int | Unset):
            status (int | Unset):
            error_code (int | Unset):
            errors (ErrorUpdateInternationalOrder400Errors | Unset):
     """

    message: str | Unset = UNSET
    status_code: int | Unset = UNSET
    status: int | Unset = UNSET
    error_code: int | Unset = UNSET
    errors: ErrorUpdateInternationalOrder400Errors | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_update_international_order_400_errors import ErrorUpdateInternationalOrder400Errors # noqa: PLC0415
        message = self.message

        status_code = self.status_code

        status = self.status

        error_code = self.error_code

        errors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message is not UNSET:
            field_dict["message"] = message
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if status is not UNSET:
            field_dict["status"] = status
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if errors is not UNSET:
            field_dict["errors"] = errors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_update_international_order_400_errors import ErrorUpdateInternationalOrder400Errors # noqa: PLC0415
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        status_code = d.pop("status_code", UNSET)

        status = d.pop("status", UNSET)

        error_code = d.pop("error_code", UNSET)

        _errors = d.pop("errors", UNSET)
        errors: ErrorUpdateInternationalOrder400Errors | Unset
        if isinstance(_errors,  Unset):
            errors = UNSET
        else:
            errors = ErrorUpdateInternationalOrder400Errors.from_dict(_errors)




        error_update_international_order_400 = cls(
            message=message,
            status_code=status_code,
            status=status,
            error_code=error_code,
            errors=errors,
        )


        error_update_international_order_400.additional_properties = d
        return error_update_international_order_400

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
