from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="InternationalOrderItem")



@_attrs_define
class InternationalOrderItem:
    """ 
        Attributes:
            name (str): Name of the product. Required; max 200 characters (longer names are cut), HTML is not allowed.
            sku (str): The sku id of the product. Required unless is_document is 1. Between 1 and 50 characters; a longer
                SKU is trimmed to its last 50 characters.
            hsn (str): Harmonised System Nomenclature code. Used to determine the category of taxation the goods fall under.
                Digits only; send it as a string so leading zeros are kept. For international orders it is required and must
                have at least 8 digits; for Indian destinations 1 to 15 digits, required when purpose_of_shipment is 2
                (commercial).
            units (int): No of units that are to be shipped. Required; a number of at least 1.
            selling_price (float): The selling price per unit in Rupee. Inclusive of GST. Required unless is_document is 1;
                0 or more and not less than the item's discount.
            category_name (str | Unset):
            tax (float | Unset): The tax percentage on the item; 0 or more.
            discount (float | Unset): The discount amount in Rupee. Inclusive of tax.
            category_id (str | Unset):
            caetgroy_code (str | Unset):
            hts_code (str | Unset): Harmonised tariff code. Not checked by default; required and 8 to 10 digits when
                international_order_type is a CargoX type and the destination is the US (not checked for marine FCL/LCL orders).
            product_description (str | Unset):
            package (int | Unset): Package index this item belongs to (MPS shipments). Used to decide whether CargoX SKU
                distinctness applies. NOTE: the rule is registered under the key 'order_items.*package' (missing dot), so no
                validation actually runs against this field.
            package_weight (int | Unset): Weight of the package this item belongs to. Rule key is
                'order_items.*package_weight' (missing dot) so it is effectively unvalidated.
            package_length (int | Unset): Length of the package this item belongs to. Rule key is
                'order_items.*package_length' (missing dot) so it is effectively unvalidated.
            package_height (int | Unset): Height of the package this item belongs to. Rule key is
                'order_items.*package_height' (missing dot) so it is effectively unvalidated.
            package_width (int | Unset): Width of the package this item belongs to. Rule key is 'order_items.*package_width'
                (missing dot) so it is effectively unvalidated.
     """

    name: str
    sku: str
    hsn: str
    units: int
    selling_price: float
    category_name: str | Unset = UNSET
    tax: float | Unset = UNSET
    discount: float | Unset = UNSET
    category_id: str | Unset = UNSET
    caetgroy_code: str | Unset = UNSET
    hts_code: str | Unset = UNSET
    product_description: str | Unset = UNSET
    package: int | Unset = UNSET
    package_weight: int | Unset = UNSET
    package_length: int | Unset = UNSET
    package_height: int | Unset = UNSET
    package_width: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sku = self.sku

        hsn = self.hsn

        units = self.units

        selling_price = self.selling_price

        category_name = self.category_name

        tax = self.tax

        discount = self.discount

        category_id = self.category_id

        caetgroy_code = self.caetgroy_code

        hts_code = self.hts_code

        product_description = self.product_description

        package = self.package

        package_weight = self.package_weight

        package_length = self.package_length

        package_height = self.package_height

        package_width = self.package_width


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "sku": sku,
            "hsn": hsn,
            "units": units,
            "selling_price": selling_price,
        })
        if category_name is not UNSET:
            field_dict["category_name"] = category_name
        if tax is not UNSET:
            field_dict["tax"] = tax
        if discount is not UNSET:
            field_dict["discount"] = discount
        if category_id is not UNSET:
            field_dict["category_id"] = category_id
        if caetgroy_code is not UNSET:
            field_dict["caetgroy_code"] = caetgroy_code
        if hts_code is not UNSET:
            field_dict["hts_code"] = hts_code
        if product_description is not UNSET:
            field_dict["product_description"] = product_description
        if package is not UNSET:
            field_dict["package"] = package
        if package_weight is not UNSET:
            field_dict["package_weight"] = package_weight
        if package_length is not UNSET:
            field_dict["package_length"] = package_length
        if package_height is not UNSET:
            field_dict["package_height"] = package_height
        if package_width is not UNSET:
            field_dict["package_width"] = package_width

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        sku = d.pop("sku")

        hsn = d.pop("hsn")

        units = d.pop("units")

        selling_price = d.pop("selling_price")

        category_name = d.pop("category_name", UNSET)

        tax = d.pop("tax", UNSET)

        discount = d.pop("discount", UNSET)

        category_id = d.pop("category_id", UNSET)

        caetgroy_code = d.pop("caetgroy_code", UNSET)

        hts_code = d.pop("hts_code", UNSET)

        product_description = d.pop("product_description", UNSET)

        package = d.pop("package", UNSET)

        package_weight = d.pop("package_weight", UNSET)

        package_length = d.pop("package_length", UNSET)

        package_height = d.pop("package_height", UNSET)

        package_width = d.pop("package_width", UNSET)

        international_order_item = cls(
            name=name,
            sku=sku,
            hsn=hsn,
            units=units,
            selling_price=selling_price,
            category_name=category_name,
            tax=tax,
            discount=discount,
            category_id=category_id,
            caetgroy_code=caetgroy_code,
            hts_code=hts_code,
            product_description=product_description,
            package=package,
            package_weight=package_weight,
            package_length=package_length,
            package_height=package_height,
            package_width=package_width,
        )


        international_order_item.additional_properties = d
        return international_order_item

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
