from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_get_order_400_message import check_error_get_order_400_message
from ..models.error_get_order_400_message import ErrorGetOrder400Message
from ..models.error_get_order_400_status_code import check_error_get_order_400_status_code
from ..models.error_get_order_400_status_code import ErrorGetOrder400StatusCode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ErrorGetOrder400")



@_attrs_define
class ErrorGetOrder400:
    """ 
        Attributes:
            message (ErrorGetOrder400Message | Unset):
            status_code (ErrorGetOrder400StatusCode | Unset):
     """

    message: ErrorGetOrder400Message | Unset = UNSET
    status_code: ErrorGetOrder400StatusCode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message: str | Unset = UNSET
        if not isinstance(self.message, Unset):
            message = self.message


        status_code: int | Unset = UNSET
        if not isinstance(self.status_code, Unset):
            status_code = self.status_code



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message is not UNSET:
            field_dict["message"] = message
        if status_code is not UNSET:
            field_dict["status_code"] = status_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _message = d.pop("message", UNSET)
        message: ErrorGetOrder400Message | Unset
        if isinstance(_message,  Unset):
            message = UNSET
        else:
            message = check_error_get_order_400_message(_message)




        _status_code = d.pop("status_code", UNSET)
        status_code: ErrorGetOrder400StatusCode | Unset
        if isinstance(_status_code,  Unset):
            status_code = UNSET
        else:
            status_code = check_error_get_order_400_status_code(_status_code)




        error_get_order_400 = cls(
            message=message,
            status_code=status_code,
        )


        error_get_order_400.additional_properties = d
        return error_get_order_400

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
