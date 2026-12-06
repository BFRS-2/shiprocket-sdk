from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MapOrderProductsBodyDataItem")



@_attrs_define
class MapOrderProductsBodyDataItem:
    """ 
        Attributes:
            order_id (int): The Shiprocket order_id specified to the order. Required; the order must currently be unmapped
                (status 10). Entries missing it are skipped.
            order_product_id (int): The product id of the product to be mapped (the order product id). Required; the item
                must currently be unmapped (status 4).
            master_sku (str): The sku id of the product. In the case of a single integrated channel, master sku is the same
                as channel_sku; otherwise it can be found using the 'Get All Products' API. Must be a SKU of your catalogue.
     """

    order_id: int
    order_product_id: int
    master_sku: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        order_product_id = self.order_product_id

        master_sku = self.master_sku


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_product_id": order_product_id,
            "master_sku": master_sku,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_product_id = d.pop("order_product_id")

        master_sku = d.pop("master_sku")

        map_order_products_body_data_item = cls(
            order_id=order_id,
            order_product_id=order_product_id,
            master_sku=master_sku,
        )


        map_order_products_body_data_item.additional_properties = d
        return map_order_products_body_data_item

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
