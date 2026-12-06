from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateInternationalOrderBodyOrderItemsItem")



@_attrs_define
class UpdateInternationalOrderBodyOrderItemsItem:
    """ 
        Attributes:
            name (str):
            units (float): Quantity ordered. Required; at least 1.
            sku (str | Unset): Optional on marine (ocean FCL/LCL) orders. On CargoX single-package orders each SKU must be
                distinct.
            category_name (str | Unset): Product category name; no validation rule.
            tax (float | Unset): Per-item tax amount; optional, 0 or more.
            hsn (str | Unset): HSN code. For international orders it is required, digits only, at least 8 digits (optional
                for marine order types). Send it as a string of digits so leading zeros are kept.
            selling_price (float | Unset): Per-unit selling price. Required unless is_document is 1; 0 or more and not less
                than the item discount.
            discount (float | Unset): Per-item discount; optional, numeric.
            category_id (str | Unset): Product category id used to derive the internal category code; no validation rule.
            caetgroy_code (str | Unset):
            hts_code (str | Unset): HTS code. Optional, except for CargoX international_order_type orders to a US
                destination, where it is required and must be 8 to 10 digits. Not required for marine orders.
            product_description (str | Unset):
            package (int | Unset): MPS package index for the item (international multi-package shipments). Used to decide
                whether CargoX distinct-SKU enforcement applies. The corresponding rule key in source is written
                'order_items.*package' (missing dot), so no per-item rule is actually enforced.
            package_weight (int | Unset): Per-package weight for MPS international shipments; rule key is written without
                the dot separator, so effectively unvalidated.
            package_length (int | Unset): Per-package length for MPS international shipments; rule key is written without
                the dot separator, so effectively unvalidated.
            package_height (int | Unset): Per-package height for MPS international shipments; rule key is written without
                the dot separator, so effectively unvalidated.
            package_width (int | Unset): Per-package width for MPS international shipments; rule key is written without the
                dot separator, so effectively unvalidated.
     """

    name: str
    units: float
    sku: str | Unset = UNSET
    category_name: str | Unset = UNSET
    tax: float | Unset = UNSET
    hsn: str | Unset = UNSET
    selling_price: float | Unset = UNSET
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

        units = self.units

        sku = self.sku

        category_name = self.category_name

        tax = self.tax

        hsn = self.hsn

        selling_price = self.selling_price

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
            "units": units,
        })
        if sku is not UNSET:
            field_dict["sku"] = sku
        if category_name is not UNSET:
            field_dict["category_name"] = category_name
        if tax is not UNSET:
            field_dict["tax"] = tax
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if selling_price is not UNSET:
            field_dict["selling_price"] = selling_price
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

        units = d.pop("units")

        sku = d.pop("sku", UNSET)

        category_name = d.pop("category_name", UNSET)

        tax = d.pop("tax", UNSET)

        hsn = d.pop("hsn", UNSET)

        selling_price = d.pop("selling_price", UNSET)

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

        update_international_order_body_order_items_item = cls(
            name=name,
            units=units,
            sku=sku,
            category_name=category_name,
            tax=tax,
            hsn=hsn,
            selling_price=selling_price,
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


        update_international_order_body_order_items_item.additional_properties = d
        return update_international_order_body_order_items_item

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
