from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateOrderBodyOrderItemsItem")



@_attrs_define
class UpdateOrderBodyOrderItemsItem:
    """ 
        Attributes:
            name (str): Product name; HTML tags not allowed. Names over 200 chars are truncated with '...' before validation
                on external routes.
            sku (str): Product SKU; required unless is_document is 1. Between 1 and 50 characters by default; a longer SKU
                is trimmed from the start before validation. May depend on your account settings.
            units (float): Quantity ordered.
            selling_price (float): Unit selling price; required unless is_document is truthy, must be >= discount for the
                same item.
            discount (float | Unset): Per-item discount (nullable numeric).
            tax (float | Unset): Tax for the item (nullable numeric, >= 0).
            hsn (str | Unset): HSN code, digits only. Domestic: 1-15 digits, required when purpose_of_shipment=2
                (COMMERCIAL). International: required with minimum 8 digits (optional on marine order types). Send as a string
                of digits so leading zeros are kept.
            image_url (str | Unset): Product image URL; used when the SKU is created as a new product in your catalogue.
                Also kept on the order line even when the SKU already exists.
            brand (str | Unset): Product brand.
            color (str | Unset): Product colour.
            weight (float | Unset): Item weight in kg, stored on the order line. Stored on the line only; the chargeable
                shipment weight is taken from the top-level `weight`.
     """

    name: str
    sku: str
    units: float
    selling_price: float
    discount: float | Unset = UNSET
    tax: float | Unset = UNSET
    hsn: str | Unset = UNSET
    image_url: str | Unset = UNSET
    brand: str | Unset = UNSET
    color: str | Unset = UNSET
    weight: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sku = self.sku

        units = self.units

        selling_price = self.selling_price

        discount = self.discount

        tax = self.tax

        hsn = self.hsn

        image_url = self.image_url

        brand = self.brand

        color = self.color

        weight = self.weight


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "sku": sku,
            "units": units,
            "selling_price": selling_price,
        })
        if discount is not UNSET:
            field_dict["discount"] = discount
        if tax is not UNSET:
            field_dict["tax"] = tax
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if image_url is not UNSET:
            field_dict["image_url"] = image_url
        if brand is not UNSET:
            field_dict["brand"] = brand
        if color is not UNSET:
            field_dict["color"] = color
        if weight is not UNSET:
            field_dict["weight"] = weight

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        sku = d.pop("sku")

        units = d.pop("units")

        selling_price = d.pop("selling_price")

        discount = d.pop("discount", UNSET)

        tax = d.pop("tax", UNSET)

        hsn = d.pop("hsn", UNSET)

        image_url = d.pop("image_url", UNSET)

        brand = d.pop("brand", UNSET)

        color = d.pop("color", UNSET)

        weight = d.pop("weight", UNSET)

        update_order_body_order_items_item = cls(
            name=name,
            sku=sku,
            units=units,
            selling_price=selling_price,
            discount=discount,
            tax=tax,
            hsn=hsn,
            image_url=image_url,
            brand=brand,
            color=color,
            weight=weight,
        )


        update_order_body_order_items_item.additional_properties = d
        return update_order_body_order_items_item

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
