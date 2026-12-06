from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.error_create_international_order_422_errors import ErrorCreateInternationalOrder422Errors





T = TypeVar("T", bound="ErrorCreateInternationalOrder422")



@_attrs_define
class ErrorCreateInternationalOrder422:
    """ 
        Attributes:
            message (str | Unset): Validation summary message — the first field error for international orders, 'Oops!
                Invalid Data.' otherwise.
            errors (ErrorCreateInternationalOrder422Errors | Unset): Field-keyed validation messages.
            status_code (int | Unset): Echoed HTTP status code.
     """

    message: str | Unset = UNSET
    errors: ErrorCreateInternationalOrder422Errors | Unset = UNSET
    status_code: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_create_international_order_422_errors import ErrorCreateInternationalOrder422Errors # noqa: PLC0415
        message = self.message

        errors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors.to_dict()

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
        from ..models.error_create_international_order_422_errors import ErrorCreateInternationalOrder422Errors # noqa: PLC0415
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        _errors = d.pop("errors", UNSET)
        errors: ErrorCreateInternationalOrder422Errors | Unset
        if isinstance(_errors,  Unset):
            errors = UNSET
        else:
            errors = ErrorCreateInternationalOrder422Errors.from_dict(_errors)




        status_code = d.pop("status_code", UNSET)

        error_create_international_order_422 = cls(
            message=message,
            errors=errors,
            status_code=status_code,
        )


        error_create_international_order_422.additional_properties = d
        return error_create_international_order_422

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
