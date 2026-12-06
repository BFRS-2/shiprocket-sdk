from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_inventory_response_200_data_item_is_combo import check_list_inventory_response_200_data_item_is_combo
from ..models.list_inventory_response_200_data_item_is_combo import ListInventoryResponse200DataItemIsCombo
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListInventoryResponse200DataItem")



@_attrs_define
class ListInventoryResponse200DataItem:
    """ 
        Attributes:
            id (int | Unset): Inventory record id.
            sku (str | Unset):
            category_name (str | Unset): The product's category code; falls back to the name of your first category when the
                product has no category code.
            is_combo (ListInventoryResponse200DataItemIsCombo | Unset):
            name (str | Unset):
            type_ (str | Unset):
            color (str | Unset): Empty string when null
            brand (str | Unset): Empty string when null
            total_quantity (int | Unset): Available plus blocked quantity.
            available_quantity (int | Unset):
            blocked_quantity (int | Unset):
            updated_on (str | Unset): When the inventory was last updated (for example '5 Jan 2026 03:04 PM'); empty string
                when never.
     """

    id: int | Unset = UNSET
    sku: str | Unset = UNSET
    category_name: str | Unset = UNSET
    is_combo: ListInventoryResponse200DataItemIsCombo | Unset = UNSET
    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    color: str | Unset = UNSET
    brand: str | Unset = UNSET
    total_quantity: int | Unset = UNSET
    available_quantity: int | Unset = UNSET
    blocked_quantity: int | Unset = UNSET
    updated_on: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sku = self.sku

        category_name = self.category_name

        is_combo: int | Unset = UNSET
        if not isinstance(self.is_combo, Unset):
            is_combo = self.is_combo


        name = self.name

        type_ = self.type_

        color = self.color

        brand = self.brand

        total_quantity = self.total_quantity

        available_quantity = self.available_quantity

        blocked_quantity = self.blocked_quantity

        updated_on = self.updated_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if category_name is not UNSET:
            field_dict["category_name"] = category_name
        if is_combo is not UNSET:
            field_dict["is_combo"] = is_combo
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if color is not UNSET:
            field_dict["color"] = color
        if brand is not UNSET:
            field_dict["brand"] = brand
        if total_quantity is not UNSET:
            field_dict["total_quantity"] = total_quantity
        if available_quantity is not UNSET:
            field_dict["available_quantity"] = available_quantity
        if blocked_quantity is not UNSET:
            field_dict["blocked_quantity"] = blocked_quantity
        if updated_on is not UNSET:
            field_dict["updated_on"] = updated_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        sku = d.pop("sku", UNSET)

        category_name = d.pop("category_name", UNSET)

        _is_combo = d.pop("is_combo", UNSET)
        is_combo: ListInventoryResponse200DataItemIsCombo | Unset
        if isinstance(_is_combo,  Unset):
            is_combo = UNSET
        else:
            is_combo = check_list_inventory_response_200_data_item_is_combo(_is_combo)




        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        color = d.pop("color", UNSET)

        brand = d.pop("brand", UNSET)

        total_quantity = d.pop("total_quantity", UNSET)

        available_quantity = d.pop("available_quantity", UNSET)

        blocked_quantity = d.pop("blocked_quantity", UNSET)

        updated_on = d.pop("updated_on", UNSET)

        list_inventory_response_200_data_item = cls(
            id=id,
            sku=sku,
            category_name=category_name,
            is_combo=is_combo,
            name=name,
            type_=type_,
            color=color,
            brand=brand,
            total_quantity=total_quantity,
            available_quantity=available_quantity,
            blocked_quantity=blocked_quantity,
            updated_on=updated_on,
        )


        list_inventory_response_200_data_item.additional_properties = d
        return list_inventory_response_200_data_item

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
