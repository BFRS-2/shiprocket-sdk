from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderItem")



@_attrs_define
class OrderItem:
    """ 
        Attributes:
            sku (str): The sku id of the product. Required unless is_document is 1. Between 1 and 50 characters; a longer
                SKU is trimmed to its last 50 characters before validation.
            name (str): Name of the product. Required; max 200 characters (longer names are cut), HTML is not allowed.
            units (int): No of units that are to be shipped. Required; a number of at least 1.
            selling_price (float): The selling price per unit in Rupee. Inclusive of GST. Required unless is_document is 1;
                0 or more and not less than the item's discount.
            discount (float | Unset): The discount amount in Rupee. Inclusive of tax.
            tax (float | Unset): The tax percentage on the item; 0 or more.
            hsn (str | Unset): Harmonised System Nomenclature code. Used to determine the category of taxation the goods
                fall under. Digits only, 1 to 15 digits; send it as a string so leading zeros are kept. Required when
                purpose_of_shipment is 2 (commercial). For international orders it is required and must have at least 8 digits.
            hts_code (str | Unset): HTS code; optional except for CargoX international types shipping to the United States,
                where it is required with 8–10 digits.
            product_description (str | Unset): International item description (nullable).
            category_name (str | Unset): Hyperlocal product category; external hyperlocal orders for newer companies must
                supply a category from the hyperlocal mapping ('hyperlocal_categories' custom error otherwise).
            shipping_plan (str | Unset): Optional shipping plan; the first non-empty value is mapped to order_tag.
            package (int | Unset): Package number for international MPS shipments.
            package_weight (int | Unset): Per-package weight (international MPS).
            package_length (int | Unset): Per-package length (international MPS).
            package_height (int | Unset): Per-package height (international MPS).
            package_width (int | Unset): Per-package width (international MPS).
            image_url (str | Unset): Product image URL; used when the SKU is created as a new product in your catalogue.
                Also stored on the order line for an existing SKU; the copy to Shiprocket storage only happens when the SKU is
                created as a new product.
            brand (str | Unset): Product brand.
            color (str | Unset): Product colour.
            weight (float | Unset): Item weight in kg, stored on the order line. Stored on the order line only; the
                chargeable/shipment weight is the top-level `weight`. Not validated.
     """

    sku: str
    name: str
    units: int
    selling_price: float
    discount: float | Unset = UNSET
    tax: float | Unset = UNSET
    hsn: str | Unset = UNSET
    hts_code: str | Unset = UNSET
    product_description: str | Unset = UNSET
    category_name: str | Unset = UNSET
    shipping_plan: str | Unset = UNSET
    package: int | Unset = UNSET
    package_weight: int | Unset = UNSET
    package_length: int | Unset = UNSET
    package_height: int | Unset = UNSET
    package_width: int | Unset = UNSET
    image_url: str | Unset = UNSET
    brand: str | Unset = UNSET
    color: str | Unset = UNSET
    weight: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        name = self.name

        units = self.units

        selling_price = self.selling_price

        discount = self.discount

        tax = self.tax

        hsn = self.hsn

        hts_code = self.hts_code

        product_description = self.product_description

        category_name = self.category_name

        shipping_plan = self.shipping_plan

        package = self.package

        package_weight = self.package_weight

        package_length = self.package_length

        package_height = self.package_height

        package_width = self.package_width

        image_url = self.image_url

        brand = self.brand

        color = self.color

        weight = self.weight


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sku": sku,
            "name": name,
            "units": units,
            "selling_price": selling_price,
        })
        if discount is not UNSET:
            field_dict["discount"] = discount
        if tax is not UNSET:
            field_dict["tax"] = tax
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if hts_code is not UNSET:
            field_dict["hts_code"] = hts_code
        if product_description is not UNSET:
            field_dict["product_description"] = product_description
        if category_name is not UNSET:
            field_dict["category_name"] = category_name
        if shipping_plan is not UNSET:
            field_dict["shippingPlan"] = shipping_plan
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
        sku = d.pop("sku")

        name = d.pop("name")

        units = d.pop("units")

        selling_price = d.pop("selling_price")

        discount = d.pop("discount", UNSET)

        tax = d.pop("tax", UNSET)

        hsn = d.pop("hsn", UNSET)

        hts_code = d.pop("hts_code", UNSET)

        product_description = d.pop("product_description", UNSET)

        category_name = d.pop("category_name", UNSET)

        shipping_plan = d.pop("shippingPlan", UNSET)

        package = d.pop("package", UNSET)

        package_weight = d.pop("package_weight", UNSET)

        package_length = d.pop("package_length", UNSET)

        package_height = d.pop("package_height", UNSET)

        package_width = d.pop("package_width", UNSET)

        image_url = d.pop("image_url", UNSET)

        brand = d.pop("brand", UNSET)

        color = d.pop("color", UNSET)

        weight = d.pop("weight", UNSET)

        order_item = cls(
            sku=sku,
            name=name,
            units=units,
            selling_price=selling_price,
            discount=discount,
            tax=tax,
            hsn=hsn,
            hts_code=hts_code,
            product_description=product_description,
            category_name=category_name,
            shipping_plan=shipping_plan,
            package=package,
            package_weight=package_weight,
            package_length=package_length,
            package_height=package_height,
            package_width=package_width,
            image_url=image_url,
            brand=brand,
            color=color,
            weight=weight,
        )


        order_item.additional_properties = d
        return order_item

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
