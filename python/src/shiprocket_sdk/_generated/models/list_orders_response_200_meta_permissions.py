from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListOrdersResponse200MetaPermissions")



@_attrs_define
class ListOrdersResponse200MetaPermissions:
    """ 
        Attributes:
            user_permission (bool | Unset): Resolved user-level RTO/order permissions.
            rto_permission (bool | Unset): Whether RTO actions are permitted for the company/user.
     """

    user_permission: bool | Unset = UNSET
    rto_permission: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        user_permission = self.user_permission

        rto_permission = self.rto_permission


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if user_permission is not UNSET:
            field_dict["user_permission"] = user_permission
        if rto_permission is not UNSET:
            field_dict["rto_permission"] = rto_permission

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_permission = d.pop("user_permission", UNSET)

        rto_permission = d.pop("rto_permission", UNSET)

        list_orders_response_200_meta_permissions = cls(
            user_permission=user_permission,
            rto_permission=rto_permission,
        )


        list_orders_response_200_meta_permissions.additional_properties = d
        return list_orders_response_200_meta_permissions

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
