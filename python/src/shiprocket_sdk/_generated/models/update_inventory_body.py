from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_inventory_body_action import check_update_inventory_body_action
from ..models.update_inventory_body_action import UpdateInventoryBodyAction
from typing import cast






T = TypeVar("T", bound="UpdateInventoryBody")



@_attrs_define
class UpdateInventoryBody:
    """ 
        Attributes:
            quantity (int): The quantity of the product you want to apply. Required; numeric, up to 8 digits.
            action (UpdateInventoryBodyAction): The action you want to perform (case-insensitive): add - adds the specified
                quantity to the product inventory; replace - replaces the existing total with the specified number; remove -
                removes the specified number from the product inventory (never below the blocked quantity). Any other value
                answers 400.
     """

    quantity: int
    action: UpdateInventoryBodyAction
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        quantity = self.quantity

        action: str = self.action


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "quantity": quantity,
            "action": action,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quantity = d.pop("quantity")

        action = check_update_inventory_body_action(d.pop("action"))




        update_inventory_body = cls(
            quantity=quantity,
            action=action,
        )


        update_inventory_body.additional_properties = d
        return update_inventory_body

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
