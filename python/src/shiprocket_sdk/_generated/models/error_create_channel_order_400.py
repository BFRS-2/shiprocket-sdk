from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ErrorCreateChannelOrder400")



@_attrs_define
class ErrorCreateChannelOrder400:
    """ 
        Attributes:
            message (str | Unset): One of: 'Inventory sync is turned off. Please add a manual order!', 'Same product cannot
                be repeated', 'Order value needs to be greater than zero for international prepaid orders.', 'Dimension cannot
                be less than 1x1x1', 'Given channel id does not exist'.
            status_code (int | Unset): HTTP status code (400).
     """

    message: str | Unset = UNSET
    status_code: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message = self.message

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
        message = d.pop("message", UNSET)

        status_code = d.pop("status_code", UNSET)

        error_create_channel_order_400 = cls(
            message=message,
            status_code=status_code,
        )


        error_create_channel_order_400.additional_properties = d
        return error_create_channel_order_400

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
