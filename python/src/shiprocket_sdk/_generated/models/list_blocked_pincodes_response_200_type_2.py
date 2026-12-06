from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListBlockedPincodesResponse200Type2")



@_attrs_define
class ListBlockedPincodesResponse200Type2:
    """ CSV download response (when `is_download=1`).

        Attributes:
            status (int): HTTP status, repeated in the body.
            blocked_pincode_enable (int): `1` when pincode blocking is enabled for your account, else `0`.
            delivery_blocked_link (str): Signed download URL of a CSV with one `pincode` column, valid for 24 hours; empty
                when nothing is blocked or blocking is disabled.
            message (str | Unset): Only when the list could not be served: `no row exists` (nothing blocked yet) or
                `blocking is disabled`.
     """

    status: int
    blocked_pincode_enable: int
    delivery_blocked_link: str
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        blocked_pincode_enable = self.blocked_pincode_enable

        delivery_blocked_link = self.delivery_blocked_link

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "blocked_pincode_enable": blocked_pincode_enable,
            "delivery_blocked_link": delivery_blocked_link,
        })
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        blocked_pincode_enable = d.pop("blocked_pincode_enable")

        delivery_blocked_link = d.pop("delivery_blocked_link")

        message = d.pop("message", UNSET)

        list_blocked_pincodes_response_200_type_2 = cls(
            status=status,
            blocked_pincode_enable=blocked_pincode_enable,
            delivery_blocked_link=delivery_blocked_link,
            message=message,
        )


        list_blocked_pincodes_response_200_type_2.additional_properties = d
        return list_blocked_pincodes_response_200_type_2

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
