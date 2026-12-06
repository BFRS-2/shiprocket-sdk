from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_get_product_400_message import check_error_get_product_400_message
from ..models.error_get_product_400_message import ErrorGetProduct400Message
from typing import cast






T = TypeVar("T", bound="ErrorGetProduct400")



@_attrs_define
class ErrorGetProduct400:
    """ 
        Attributes:
            message (ErrorGetProduct400Message): Error message.
            status_code (int): HTTP status code, 400.
     """

    message: ErrorGetProduct400Message
    status_code: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message: str = self.message

        status_code = self.status_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "message": message,
            "status_code": status_code,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = check_error_get_product_400_message(d.pop("message"))




        status_code = d.pop("status_code")

        error_get_product_400 = cls(
            message=message,
            status_code=status_code,
        )


        error_get_product_400.additional_properties = d
        return error_get_product_400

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
