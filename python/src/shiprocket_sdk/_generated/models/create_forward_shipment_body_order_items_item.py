from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateForwardShipmentBodyOrderItemsItem")



@_attrs_define
class CreateForwardShipmentBodyOrderItemsItem:
    """ 
        Attributes:
            name (str): The name of the product. Required; max 200 characters, HTML not allowed.
            sku (str): SKU code of the product. Required; 1 to 50 characters.
            units (int): Number of units. Required; at least 1.
            selling_price (float): The selling price of each unit inclusive of GST. Required; numeric.
            hsn (str | Unset): HSN code if available. Digits only, 1 to 15 digits; send it as a string so leading zeros are
                kept. Required when purpose_of_shipment is 2 (commercial).
            tax (float | Unset): The tax applied in percent.
            discount (float | Unset): The discount amount inclusive of tax.
     """

    name: str
    sku: str
    units: int
    selling_price: float
    hsn: str | Unset = UNSET
    tax: float | Unset = UNSET
    discount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sku = self.sku

        units = self.units

        selling_price = self.selling_price

        hsn = self.hsn

        tax = self.tax

        discount = self.discount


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
        if tax is not UNSET:
            field_dict["tax"] = tax
        if discount is not UNSET:
            field_dict["discount"] = discount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        sku = d.pop("sku")

        units = d.pop("units")

        selling_price = d.pop("selling_price")

        hsn = d.pop("hsn", UNSET)

        tax = d.pop("tax", UNSET)

        discount = d.pop("discount", UNSET)

        create_forward_shipment_body_order_items_item = cls(
            name=name,
            sku=sku,
            units=units,
            selling_price=selling_price,
            hsn=hsn,
            tax=tax,
            discount=discount,
        )


        create_forward_shipment_body_order_items_item.additional_properties = d
        return create_forward_shipment_body_order_items_item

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
