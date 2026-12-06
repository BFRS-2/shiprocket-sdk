from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ErrorCreateOrder400")



@_attrs_define
class ErrorCreateOrder400:
    """ 
        Attributes:
            message (str | Unset): Error message.
            status_code (int | Unset): 400.
            error (str | Unset):
            awb_assign_error (str | Unset): Only in the auto-AWB failure variant: AWB assignment error message alongside
                order_id, shipment_id, status and other 200-shape fields.
     """

    message: str | Unset = UNSET
    status_code: int | Unset = UNSET
    error: str | Unset = UNSET
    awb_assign_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message = self.message

        status_code = self.status_code

        error = self.error

        awb_assign_error = self.awb_assign_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message is not UNSET:
            field_dict["message"] = message
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if error is not UNSET:
            field_dict["error"] = error
        if awb_assign_error is not UNSET:
            field_dict["awb_assign_error"] = awb_assign_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        status_code = d.pop("status_code", UNSET)

        error = d.pop("error", UNSET)

        awb_assign_error = d.pop("awb_assign_error", UNSET)

        error_create_order_400 = cls(
            message=message,
            status_code=status_code,
            error=error,
            awb_assign_error=awb_assign_error,
        )


        error_create_order_400.additional_properties = d
        return error_create_order_400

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
