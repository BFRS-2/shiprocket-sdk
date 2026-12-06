from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateInternationalShipmentBodyOrderItemsItem")



@_attrs_define
class CreateInternationalShipmentBodyOrderItemsItem:
    """ 
        Attributes:
            name (str): Product name. Required; at most 200 characters.
            sku (str): Product SKU. Required; 1 to 50 characters.
            units (float): Quantity of this item. Required; at least 1.
            selling_price (float): Per-unit selling price. Required, numeric. Rounded to 2 decimal places when stored.
            hsn (str | Unset): HSN code. Digits only and exactly 8 digits whenever the key is sent; mandatory when
                purpose_of_shipment is 2 (commercial). Send it as a string of digits so leading zeros are kept.
            discount (float | Unset): Per-item discount; optional, numeric. Rounded to 2 decimal places when stored.
            tax (float | Unset): Per-item tax; optional, numeric. Rounded to 2 decimal places when stored.
     """

    name: str
    sku: str
    units: float
    selling_price: float
    hsn: str | Unset = UNSET
    discount: float | Unset = UNSET
    tax: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sku = self.sku

        units = self.units

        selling_price = self.selling_price

        hsn = self.hsn

        discount = self.discount

        tax = self.tax


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "sku": sku,
            "units": units,
            "selling_price": selling_price,
        })
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if discount is not UNSET:
            field_dict["discount"] = discount
        if tax is not UNSET:
            field_dict["tax"] = tax

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        sku = d.pop("sku")

        units = d.pop("units")

        selling_price = d.pop("selling_price")

        hsn = d.pop("hsn", UNSET)

        discount = d.pop("discount", UNSET)

        tax = d.pop("tax", UNSET)

        create_international_shipment_body_order_items_item = cls(
            name=name,
            sku=sku,
            units=units,
            selling_price=selling_price,
            hsn=hsn,
            discount=discount,
            tax=tax,
        )


        create_international_shipment_body_order_items_item.additional_properties = d
        return create_international_shipment_body_order_items_item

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
