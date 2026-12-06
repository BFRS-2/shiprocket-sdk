from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateExchangeOrderBodyOrderItemsItem")



@_attrs_define
class CreateExchangeOrderBodyOrderItemsItem:
    """ 
        Attributes:
            name (str): Name of the product. Required; max 255 characters.
            selling_price (float): Price of the product. Required; numeric.
            units (float): Quantity of the product. Required; at least 1.
            hsn (str): HSN code of the product. Digits only, 1 to 15; send it as a string so leading zeros are kept.
            sku (str): SKU of the product being returned. Required; 1 to 50 characters.
            exchange_item_name (str): Exchange item name. Required; max 255 characters.
            exchange_item_sku (str): Exchange item SKU (the replacement product). Required; 1 to 50 characters.
            tax (float | Unset): Tax on the item.
            discount (float | Unset): Discount on the item.
            brand (str | Unset):
            color (str | Unset):
            exchange_item_id (str | Unset): Exchange item ID: the id of the replacement product in your catalogue, used as
                the product id of the replacement line.
            qc_enable (bool | Unset):
            qc_product_name (str | Unset):
            qc_product_image (str | Unset):
            qc_brand (str | Unset):
            qc_color (str | Unset):
            qc_size (str | Unset):
            qc_used_check (str | Unset):
            qc_sealtag_check (str | Unset):
            qc_brand_box (str | Unset):
            qc_check_damaged_product (str | Unset):
            exchange_item_hsn (str | Unset): HSN code of the replacement product (1-15 digits, nullable).
            exchange_selling_price (float | Unset): Selling price of the exchange item. When you send it, it replaces
                `selling_price` on the forward line.
     """

    name: str
    selling_price: float
    units: float
    hsn: str
    sku: str
    exchange_item_name: str
    exchange_item_sku: str
    tax: float | Unset = UNSET
    discount: float | Unset = UNSET
    brand: str | Unset = UNSET
    color: str | Unset = UNSET
    exchange_item_id: str | Unset = UNSET
    qc_enable: bool | Unset = UNSET
    qc_product_name: str | Unset = UNSET
    qc_product_image: str | Unset = UNSET
    qc_brand: str | Unset = UNSET
    qc_color: str | Unset = UNSET
    qc_size: str | Unset = UNSET
    qc_used_check: str | Unset = UNSET
    qc_sealtag_check: str | Unset = UNSET
    qc_brand_box: str | Unset = UNSET
    qc_check_damaged_product: str | Unset = UNSET
    exchange_item_hsn: str | Unset = UNSET
    exchange_selling_price: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        selling_price = self.selling_price

        units = self.units

        hsn = self.hsn

        sku = self.sku

        exchange_item_name = self.exchange_item_name

        exchange_item_sku = self.exchange_item_sku

        tax = self.tax

        discount = self.discount

        brand = self.brand

        color = self.color

        exchange_item_id = self.exchange_item_id

        qc_enable = self.qc_enable

        qc_product_name = self.qc_product_name

        qc_product_image = self.qc_product_image

        qc_brand = self.qc_brand

        qc_color = self.qc_color

        qc_size = self.qc_size

        qc_used_check = self.qc_used_check

        qc_sealtag_check = self.qc_sealtag_check

        qc_brand_box = self.qc_brand_box

        qc_check_damaged_product = self.qc_check_damaged_product

        exchange_item_hsn = self.exchange_item_hsn

        exchange_selling_price = self.exchange_selling_price


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "selling_price": selling_price,
            "units": units,
            "hsn": hsn,
            "sku": sku,
            "exchange_item_name": exchange_item_name,
            "exchange_item_sku": exchange_item_sku,
        })
        if tax is not UNSET:
            field_dict["tax"] = tax
        if discount is not UNSET:
            field_dict["discount"] = discount
        if brand is not UNSET:
            field_dict["brand"] = brand
        if color is not UNSET:
            field_dict["color"] = color
        if exchange_item_id is not UNSET:
            field_dict["exchange_item_id"] = exchange_item_id
        if qc_enable is not UNSET:
            field_dict["qc_enable"] = qc_enable
        if qc_product_name is not UNSET:
            field_dict["qc_product_name"] = qc_product_name
        if qc_product_image is not UNSET:
            field_dict["qc_product_image"] = qc_product_image
        if qc_brand is not UNSET:
            field_dict["qc_brand"] = qc_brand
        if qc_color is not UNSET:
            field_dict["qc_color"] = qc_color
        if qc_size is not UNSET:
            field_dict["qc_size"] = qc_size
        if qc_used_check is not UNSET:
            field_dict["qc_used_check"] = qc_used_check
        if qc_sealtag_check is not UNSET:
            field_dict["qc_sealtag_check"] = qc_sealtag_check
        if qc_brand_box is not UNSET:
            field_dict["qc_brand_box"] = qc_brand_box
        if qc_check_damaged_product is not UNSET:
            field_dict["qc_check_damaged_product"] = qc_check_damaged_product
        if exchange_item_hsn is not UNSET:
            field_dict["exchange_item_hsn"] = exchange_item_hsn
        if exchange_selling_price is not UNSET:
            field_dict["exchange_selling_price"] = exchange_selling_price

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        selling_price = d.pop("selling_price")

        units = d.pop("units")

        hsn = d.pop("hsn")

        sku = d.pop("sku")

        exchange_item_name = d.pop("exchange_item_name")

        exchange_item_sku = d.pop("exchange_item_sku")

        tax = d.pop("tax", UNSET)

        discount = d.pop("discount", UNSET)

        brand = d.pop("brand", UNSET)

        color = d.pop("color", UNSET)

        exchange_item_id = d.pop("exchange_item_id", UNSET)

        qc_enable = d.pop("qc_enable", UNSET)

        qc_product_name = d.pop("qc_product_name", UNSET)

        qc_product_image = d.pop("qc_product_image", UNSET)

        qc_brand = d.pop("qc_brand", UNSET)

        qc_color = d.pop("qc_color", UNSET)

        qc_size = d.pop("qc_size", UNSET)

        qc_used_check = d.pop("qc_used_check", UNSET)

        qc_sealtag_check = d.pop("qc_sealtag_check", UNSET)

        qc_brand_box = d.pop("qc_brand_box", UNSET)

        qc_check_damaged_product = d.pop("qc_check_damaged_product", UNSET)

        exchange_item_hsn = d.pop("exchange_item_hsn", UNSET)

        exchange_selling_price = d.pop("exchange_selling_price", UNSET)

        create_exchange_order_body_order_items_item = cls(
            name=name,
            selling_price=selling_price,
            units=units,
            hsn=hsn,
            sku=sku,
            exchange_item_name=exchange_item_name,
            exchange_item_sku=exchange_item_sku,
            tax=tax,
            discount=discount,
            brand=brand,
            color=color,
            exchange_item_id=exchange_item_id,
            qc_enable=qc_enable,
            qc_product_name=qc_product_name,
            qc_product_image=qc_product_image,
            qc_brand=qc_brand,
            qc_color=qc_color,
            qc_size=qc_size,
            qc_used_check=qc_used_check,
            qc_sealtag_check=qc_sealtag_check,
            qc_brand_box=qc_brand_box,
            qc_check_damaged_product=qc_check_damaged_product,
            exchange_item_hsn=exchange_item_hsn,
            exchange_selling_price=exchange_selling_price,
        )


        create_exchange_order_body_order_items_item.additional_properties = d
        return create_exchange_order_body_order_items_item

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
