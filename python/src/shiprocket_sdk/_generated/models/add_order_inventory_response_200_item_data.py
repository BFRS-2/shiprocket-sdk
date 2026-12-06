from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AddOrderInventoryResponse200ItemData")



@_attrs_define
class AddOrderInventoryResponse200ItemData:
    """ Echo of the submitted entry.

        Attributes:
            order_id (int | Unset):
            order_product_id (int | Unset):
            quantity (int | Unset):
            action (str | Unset):
     """

    order_id: int | Unset = UNSET
    order_product_id: int | Unset = UNSET
    quantity: int | Unset = UNSET
    action: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        order_product_id = self.order_product_id

        quantity = self.quantity

        action = self.action


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if order_product_id is not UNSET:
            field_dict["order_product_id"] = order_product_id
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if action is not UNSET:
            field_dict["action"] = action

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("order_id", UNSET)

        order_product_id = d.pop("order_product_id", UNSET)

        quantity = d.pop("quantity", UNSET)

        action = d.pop("action", UNSET)

        add_order_inventory_response_200_item_data = cls(
            order_id=order_id,
            order_product_id=order_product_id,
            quantity=quantity,
            action=action,
        )


        add_order_inventory_response_200_item_data.additional_properties = d
        return add_order_inventory_response_200_item_data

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
