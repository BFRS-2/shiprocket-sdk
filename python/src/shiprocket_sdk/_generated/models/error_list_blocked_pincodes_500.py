from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ErrorListBlockedPincodes500")



@_attrs_define
class ErrorListBlockedPincodes500:
    """ 
        Attributes:
            status (int): HTTP status, repeated in the body.
            message (str): Why the request failed.
            blocked_pincode_enable (int | Unset): Download mode only: always `0` / empty on an error.
            delivery_blocked_link (str | Unset): Download mode only: always `0` / empty on an error.
     """

    status: int
    message: str
    blocked_pincode_enable: int | Unset = UNSET
    delivery_blocked_link: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        message = self.message

        blocked_pincode_enable = self.blocked_pincode_enable

        delivery_blocked_link = self.delivery_blocked_link


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "message": message,
        })
        if blocked_pincode_enable is not UNSET:
            field_dict["blocked_pincode_enable"] = blocked_pincode_enable
        if delivery_blocked_link is not UNSET:
            field_dict["delivery_blocked_link"] = delivery_blocked_link

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        message = d.pop("message")

        blocked_pincode_enable = d.pop("blocked_pincode_enable", UNSET)

        delivery_blocked_link = d.pop("delivery_blocked_link", UNSET)

        error_list_blocked_pincodes_500 = cls(
            status=status,
            message=message,
            blocked_pincode_enable=blocked_pincode_enable,
            delivery_blocked_link=delivery_blocked_link,
        )


        error_list_blocked_pincodes_500.additional_properties = d
        return error_list_blocked_pincodes_500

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
