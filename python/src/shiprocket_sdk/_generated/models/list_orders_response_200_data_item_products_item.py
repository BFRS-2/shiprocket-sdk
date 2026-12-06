from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListOrdersResponse200DataItemProductsItem")



@_attrs_define
class ListOrdersResponse200DataItemProductsItem:
    """ 
        Attributes:
            id (int | Unset): Order product id.
            channel_order_product_id (str | Unset): Channel-side product id.
            name (str | Unset): Product name.
            quantity (int | Unset): Quantity ordered.
            product_id (int | Unset): Catalog product id (when matched).
            price (float | Unset): MRP/Unit price.
            hsn (str | Unset): HSN code.
            sku (str | Unset): Channel SKU.
            tax (str | Unset): Tax percentage.
            category_code (str | Unset): Category code.
            category_name (str | Unset): Category name.
     """

    id: int | Unset = UNSET
    channel_order_product_id: str | Unset = UNSET
    name: str | Unset = UNSET
    quantity: int | Unset = UNSET
    product_id: int | Unset = UNSET
    price: float | Unset = UNSET
    hsn: str | Unset = UNSET
    sku: str | Unset = UNSET
    tax: str | Unset = UNSET
    category_code: str | Unset = UNSET
    category_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        channel_order_product_id = self.channel_order_product_id

        name = self.name

        quantity = self.quantity

        product_id = self.product_id

        price = self.price

        hsn = self.hsn

        sku = self.sku

        tax = self.tax

        category_code = self.category_code

        category_name = self.category_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if channel_order_product_id is not UNSET:
            field_dict["channel_order_product_id"] = channel_order_product_id
        if name is not UNSET:
            field_dict["name"] = name
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if price is not UNSET:
            field_dict["price"] = price
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if sku is not UNSET:
            field_dict["sku"] = sku
        if tax is not UNSET:
            field_dict["tax"] = tax
        if category_code is not UNSET:
            field_dict["category_code"] = category_code
        if category_name is not UNSET:
            field_dict["category_name"] = category_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        channel_order_product_id = d.pop("channel_order_product_id", UNSET)

        name = d.pop("name", UNSET)

        quantity = d.pop("quantity", UNSET)

        product_id = d.pop("product_id", UNSET)

        price = d.pop("price", UNSET)

        hsn = d.pop("hsn", UNSET)

        sku = d.pop("sku", UNSET)

        tax = d.pop("tax", UNSET)

        category_code = d.pop("category_code", UNSET)

        category_name = d.pop("category_name", UNSET)

        list_orders_response_200_data_item_products_item = cls(
            id=id,
            channel_order_product_id=channel_order_product_id,
            name=name,
            quantity=quantity,
            product_id=product_id,
            price=price,
            hsn=hsn,
            sku=sku,
            tax=tax,
            category_code=category_code,
            category_name=category_name,
        )


        list_orders_response_200_data_item_products_item.additional_properties = d
        return list_orders_response_200_data_item_products_item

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
