from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateBlockedPincodesBodyPostcode")



@_attrs_define
class UpdateBlockedPincodesBodyPostcode:
    """ The pincodes to block or unblock. Send at least one of `pickup_blocked` or `delivery_blocked` (an empty array counts
    as sent).

        Attributes:
            delivery_blocked (list[str]): Pincodes to block or unblock for delivery. Required (an empty list is accepted).
            pickup_blocked (list[str] | Unset): Pincodes to block or unblock for pickup. Stored, but not returned by `GET
                /block-pincodes/get`, which lists the delivery side only.
     """

    delivery_blocked: list[str]
    pickup_blocked: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        delivery_blocked = self.delivery_blocked



        pickup_blocked: list[str] | Unset = UNSET
        if not isinstance(self.pickup_blocked, Unset):
            pickup_blocked = self.pickup_blocked




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "delivery_blocked": delivery_blocked,
        })
        if pickup_blocked is not UNSET:
            field_dict["pickup_blocked"] = pickup_blocked

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delivery_blocked = cast(list[str], d.pop("delivery_blocked"))


        pickup_blocked = cast(list[str], d.pop("pickup_blocked", UNSET))


        update_blocked_pincodes_body_postcode = cls(
            delivery_blocked=delivery_blocked,
            pickup_blocked=pickup_blocked,
        )


        update_blocked_pincodes_body_postcode.additional_properties = d
        return update_blocked_pincodes_body_postcode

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
