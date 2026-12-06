from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListBlockedPincodesResponse200Type0")



@_attrs_define
class ListBlockedPincodesResponse200Type0:
    """ Paginated list response (default mode).

        Attributes:
            status (int): HTTP status, repeated in the body.
            blocked_pincode_enable (int): `1` when pincode blocking is enabled for your account, else `0`.
            count (int): Total blocked delivery pincodes for your account.
            delivery_blocked_pincode (list[str]): Blocked delivery pincodes on this page (or matching the prefix); empty
                when nothing matches or blocking is disabled.
            per_page (int): Page size actually applied.
            current_page (int): Page number actually applied.
            message (str | Unset): Only when the list could not be served: `no row exists` (nothing blocked yet) or
                `blocking is disabled`.
     """

    status: int
    blocked_pincode_enable: int
    count: int
    delivery_blocked_pincode: list[str]
    per_page: int
    current_page: int
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        blocked_pincode_enable = self.blocked_pincode_enable

        count = self.count

        delivery_blocked_pincode = self.delivery_blocked_pincode



        per_page = self.per_page

        current_page = self.current_page

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "blocked_pincode_enable": blocked_pincode_enable,
            "count": count,
            "delivery_blocked_pincode": delivery_blocked_pincode,
            "per_page": per_page,
            "current_page": current_page,
        })
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        blocked_pincode_enable = d.pop("blocked_pincode_enable")

        count = d.pop("count")

        delivery_blocked_pincode = cast(list[str], d.pop("delivery_blocked_pincode"))


        per_page = d.pop("per_page")

        current_page = d.pop("current_page")

        message = d.pop("message", UNSET)

        list_blocked_pincodes_response_200_type_0 = cls(
            status=status,
            blocked_pincode_enable=blocked_pincode_enable,
            count=count,
            delivery_blocked_pincode=delivery_blocked_pincode,
            per_page=per_page,
            current_page=current_page,
            message=message,
        )


        list_blocked_pincodes_response_200_type_0.additional_properties = d
        return list_blocked_pincodes_response_200_type_0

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
