from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateInventoryResponse200Data")



@_attrs_define
class UpdateInventoryResponse200Data:
    """ 
        Attributes:
            available_quantity (int | Unset): Available (unblocked) stock after the update.
            blocked_quantity (int | Unset): Stock currently blocked against orders.
            total_quantity (int | Unset): available_quantity + blocked_quantity.
     """

    available_quantity: int | Unset = UNSET
    blocked_quantity: int | Unset = UNSET
    total_quantity: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        available_quantity = self.available_quantity

        blocked_quantity = self.blocked_quantity

        total_quantity = self.total_quantity


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if available_quantity is not UNSET:
            field_dict["available_quantity"] = available_quantity
        if blocked_quantity is not UNSET:
            field_dict["blocked_quantity"] = blocked_quantity
        if total_quantity is not UNSET:
            field_dict["total_quantity"] = total_quantity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available_quantity = d.pop("available_quantity", UNSET)

        blocked_quantity = d.pop("blocked_quantity", UNSET)

        total_quantity = d.pop("total_quantity", UNSET)

        update_inventory_response_200_data = cls(
            available_quantity=available_quantity,
            blocked_quantity=blocked_quantity,
            total_quantity=total_quantity,
        )


        update_inventory_response_200_data.additional_properties = d
        return update_inventory_response_200_data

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
