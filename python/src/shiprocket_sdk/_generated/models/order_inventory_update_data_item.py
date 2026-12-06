from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.order_inventory_update_data_item_action import check_order_inventory_update_data_item_action
from ..models.order_inventory_update_data_item_action import OrderInventoryUpdateDataItemAction
from typing import cast






T = TypeVar("T", bound="OrderInventoryUpdateDataItem")



@_attrs_define
class OrderInventoryUpdateDataItem:
    """ 
        Attributes:
            order_id (int): The Shiprocket order_id specified to the order. Required; the order must be unmapped or
                unfulfillable (status 10 or 11). Entries missing it are skipped.
            order_product_id (int): The product id of the product to be added (the order product id returned by Get Specific
                Order Details). Required; the item must be unfulfillable or partially blocked (status 3 or 8).
            quantity (int): The number of items you want to add. Required; the total of available + blocked + quantity
                cannot exceed 99999999.
            action (OrderInventoryUpdateDataItemAction): The action you want to carry out. Is 'add' (the only action that
                changes stock).
     """

    order_id: int
    order_product_id: int
    quantity: int
    action: OrderInventoryUpdateDataItemAction
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        order_product_id = self.order_product_id

        quantity = self.quantity

        action: str = self.action


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_product_id": order_product_id,
            "quantity": quantity,
            "action": action,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_product_id = d.pop("order_product_id")

        quantity = d.pop("quantity")

        action = check_order_inventory_update_data_item_action(d.pop("action"))




        order_inventory_update_data_item = cls(
            order_id=order_id,
            order_product_id=order_product_id,
            quantity=quantity,
            action=action,
        )


        order_inventory_update_data_item.additional_properties = d
        return order_inventory_update_data_item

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
