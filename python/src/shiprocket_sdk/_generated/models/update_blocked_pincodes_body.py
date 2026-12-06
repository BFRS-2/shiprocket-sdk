from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_blocked_pincodes_body_action import check_update_blocked_pincodes_body_action
from ..models.update_blocked_pincodes_body_action import UpdateBlockedPincodesBodyAction
from typing import cast

if TYPE_CHECKING:
  from ..models.update_blocked_pincodes_body_postcode import UpdateBlockedPincodesBodyPostcode





T = TypeVar("T", bound="UpdateBlockedPincodesBody")



@_attrs_define
class UpdateBlockedPincodesBody:
    """ 
        Attributes:
            action (UpdateBlockedPincodesBodyAction): `block` adds the pincodes to your block list, `unblock` removes them.
                Case-insensitive; any other value answers 400.
            postcode (UpdateBlockedPincodesBodyPostcode): The pincodes to block or unblock. Send at least one of
                `pickup_blocked` or `delivery_blocked` (an empty array counts as sent).
     """

    action: UpdateBlockedPincodesBodyAction
    postcode: UpdateBlockedPincodesBodyPostcode
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_blocked_pincodes_body_postcode import UpdateBlockedPincodesBodyPostcode # noqa: PLC0415
        action: str = self.action

        postcode = self.postcode.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "action": action,
            "postcode": postcode,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_blocked_pincodes_body_postcode import UpdateBlockedPincodesBodyPostcode # noqa: PLC0415
        d = dict(src_dict)
        action = check_update_blocked_pincodes_body_action(d.pop("action"))




        postcode = UpdateBlockedPincodesBodyPostcode.from_dict(d.pop("postcode"))




        update_blocked_pincodes_body = cls(
            action=action,
            postcode=postcode,
        )


        update_blocked_pincodes_body.additional_properties = d
        return update_blocked_pincodes_body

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
