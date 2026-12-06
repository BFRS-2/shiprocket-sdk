from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="MapOrderProductsResponse200ItemData")



@_attrs_define
class MapOrderProductsResponse200ItemData:
    """ The submitted mapping item echoed back verbatim (including any extra keys).

        Attributes:
            order_id (int | Unset):
            order_product_id (int | Unset):
            master_sku (str | Unset):
     """

    order_id: int | Unset = UNSET
    order_product_id: int | Unset = UNSET
    master_sku: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        order_product_id = self.order_product_id

        master_sku = self.master_sku


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if order_product_id is not UNSET:
            field_dict["order_product_id"] = order_product_id
        if master_sku is not UNSET:
            field_dict["master_sku"] = master_sku

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("order_id", UNSET)

        order_product_id = d.pop("order_product_id", UNSET)

        master_sku = d.pop("master_sku", UNSET)

        map_order_products_response_200_item_data = cls(
            order_id=order_id,
            order_product_id=order_product_id,
            master_sku=master_sku,
        )


        map_order_products_response_200_item_data.additional_properties = d
        return map_order_products_response_200_item_data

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
