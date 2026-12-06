from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ReturnOrderItem")



@_attrs_define
class ReturnOrderItem:
    """ 
        Attributes:
            sku (str): The sku id of the product. Required; 1 to 70 characters. A SKU that is not in your catalogue is
                created as a product.
            name (str): Name of the product. Required; max 255 characters.
            units (int): No of units that are to be returned. Required; a number of at least 1.
            selling_price (float): The selling price per unit in Rupee. Inclusive of GST. Required; numeric.
            discount (float | Unset): The discount amount in Rupee. Inclusive of tax.
            qc_enable (bool | Unset): If True, QC will be performed for that product (QC is performed only for a single SKU
                per order). Accepts true/false or 1/0. Quality check must be enabled on your account.
            hsn (str | Unset): Harmonised System Nomenclature code. Used to determine the category of taxation the goods
                fall under. Digits only, 1 to 15 digits; send it as a string so leading zeros are kept.
            brand (str | Unset): Product brand.
            qc_size (str | Unset): The size of the product, for the pickup agent to verify during the quality check.
                Accepted only when the size check is enabled in your account's QC settings (400 otherwise).
            tax (float | Unset): Item tax. Used for the tax and unit-price calculation only when inventory sync is off; with
                inventory sync on, tax is recomputed from the catalogue and the value you send is not kept.
            qc_used_check (bool | Unset): Eligible product categories: all. The pickup agent will check the product being
                handed over for clear signs of usage. Can be either 0 or 1. Accepted only when the check is enabled in your
                account's QC settings (400 otherwise).
            qc_sealtag_check (bool | Unset): Eligible product categories: all. The pickup agent will check if the seal tag
                is intact on the products received from the buyer. Can be either 0 or 1. Accepted only when the check is enabled
                in your account's QC settings (400 otherwise).
            qc_product_image (str | Unset): If qc_enable is set True, then the product image URL should be passed in this
                parameter (only png/jpg format supported). It must be a valid URL and is required when the SKU has no quality-
                check record yet.
            qc_brand (str | Unset): The brand of the product, for the pickup agent to verify during the quality check.
                Accepted only when the brand check is enabled in your account's QC settings (400 otherwise).
            qc_color (str | Unset): The color of the product, for the pickup agent to verify during the quality check. Read
                only for items with `qc_enable` set; it is then accepted only when the colour check is enabled in your QC
                settings (400 otherwise).
            qc_brand_tag (bool | Unset): Eligible categories: selective, like footwear and apparel. The pickup agent will
                cross-check the provided brand name, which should match the brand tag affixed to the item(s). Can be either 0 or
                1. Accepted only when the brand-tag check is enabled in your account's QC settings (400 otherwise).
            qc_check_damaged_product (str | Unset): Eligible product categories: all. The pickup agent will check the
                product for any signs of damage. Can be either yes or no. Accepted only when the damage check is enabled in your
                account's QC settings (400 otherwise).
            qc_ean_barcode (str | Unset): EAN/Barcode of the product, for the pickup agent to verify during the quality
                check. Accepted only when the barcode check is enabled in your account's QC settings (400 otherwise).
            qc_product_imei (str | Unset): IMEI of the device, for the pickup agent to verify during the quality check.
                Accepted only when the IMEI check is enabled in your account's QC settings (400 otherwise).
            qc_product_name (str | Unset): If qc_enable is set True, then the product name should be passed in this
                parameter.
            qc_serial_no (str | Unset): The serial number of the product, for the pickup agent to verify during the quality
                check. Accepted only when the serial-number check is enabled in your account's QC settings (400 otherwise).
     """

    sku: str
    name: str
    units: int
    selling_price: float
    discount: float | Unset = UNSET
    qc_enable: bool | Unset = UNSET
    hsn: str | Unset = UNSET
    brand: str | Unset = UNSET
    qc_size: str | Unset = UNSET
    tax: float | Unset = UNSET
    qc_used_check: bool | Unset = UNSET
    qc_sealtag_check: bool | Unset = UNSET
    qc_product_image: str | Unset = UNSET
    qc_brand: str | Unset = UNSET
    qc_color: str | Unset = UNSET
    qc_brand_tag: bool | Unset = UNSET
    qc_check_damaged_product: str | Unset = UNSET
    qc_ean_barcode: str | Unset = UNSET
    qc_product_imei: str | Unset = UNSET
    qc_product_name: str | Unset = UNSET
    qc_serial_no: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        name = self.name

        units = self.units

        selling_price = self.selling_price

        discount = self.discount

        qc_enable = self.qc_enable

        hsn = self.hsn

        brand = self.brand

        qc_size = self.qc_size

        tax = self.tax

        qc_used_check = self.qc_used_check

        qc_sealtag_check = self.qc_sealtag_check

        qc_product_image = self.qc_product_image

        qc_brand = self.qc_brand

        qc_color = self.qc_color

        qc_brand_tag = self.qc_brand_tag

        qc_check_damaged_product = self.qc_check_damaged_product

        qc_ean_barcode = self.qc_ean_barcode

        qc_product_imei = self.qc_product_imei

        qc_product_name = self.qc_product_name

        qc_serial_no = self.qc_serial_no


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
        if qc_enable is not UNSET:
            field_dict["qc_enable"] = qc_enable
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if brand is not UNSET:
            field_dict["brand"] = brand
        if qc_size is not UNSET:
            field_dict["qc_size"] = qc_size
        if tax is not UNSET:
            field_dict["tax"] = tax
        if qc_used_check is not UNSET:
            field_dict["qc_used_check"] = qc_used_check
        if qc_sealtag_check is not UNSET:
            field_dict["qc_sealtag_check"] = qc_sealtag_check
        if qc_product_image is not UNSET:
            field_dict["qc_product_image"] = qc_product_image
        if qc_brand is not UNSET:
            field_dict["qc_brand"] = qc_brand
        if qc_color is not UNSET:
            field_dict["qc_color"] = qc_color
        if qc_brand_tag is not UNSET:
            field_dict["qc_brand_tag"] = qc_brand_tag
        if qc_check_damaged_product is not UNSET:
            field_dict["qc_check_damaged_product"] = qc_check_damaged_product
        if qc_ean_barcode is not UNSET:
            field_dict["qc_ean_barcode"] = qc_ean_barcode
        if qc_product_imei is not UNSET:
            field_dict["qc_product_imei"] = qc_product_imei
        if qc_product_name is not UNSET:
            field_dict["qc_product_name"] = qc_product_name
        if qc_serial_no is not UNSET:
            field_dict["qc_serial_no"] = qc_serial_no

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sku = d.pop("sku")

        name = d.pop("name")

        units = d.pop("units")

        selling_price = d.pop("selling_price")

        discount = d.pop("discount", UNSET)

        qc_enable = d.pop("qc_enable", UNSET)

        hsn = d.pop("hsn", UNSET)

        brand = d.pop("brand", UNSET)

        qc_size = d.pop("qc_size", UNSET)

        tax = d.pop("tax", UNSET)

        qc_used_check = d.pop("qc_used_check", UNSET)

        qc_sealtag_check = d.pop("qc_sealtag_check", UNSET)

        qc_product_image = d.pop("qc_product_image", UNSET)

        qc_brand = d.pop("qc_brand", UNSET)

        qc_color = d.pop("qc_color", UNSET)

        qc_brand_tag = d.pop("qc_brand_tag", UNSET)

        qc_check_damaged_product = d.pop("qc_check_damaged_product", UNSET)

        qc_ean_barcode = d.pop("qc_ean_barcode", UNSET)

        qc_product_imei = d.pop("qc_product_imei", UNSET)

        qc_product_name = d.pop("qc_product_name", UNSET)

        qc_serial_no = d.pop("qc_serial_no", UNSET)

        return_order_item = cls(
            sku=sku,
            name=name,
            units=units,
            selling_price=selling_price,
            discount=discount,
            qc_enable=qc_enable,
            hsn=hsn,
            brand=brand,
            qc_size=qc_size,
            tax=tax,
            qc_used_check=qc_used_check,
            qc_sealtag_check=qc_sealtag_check,
            qc_product_image=qc_product_image,
            qc_brand=qc_brand,
            qc_color=qc_color,
            qc_brand_tag=qc_brand_tag,
            qc_check_damaged_product=qc_check_damaged_product,
            qc_ean_barcode=qc_ean_barcode,
            qc_product_imei=qc_product_imei,
            qc_product_name=qc_product_name,
            qc_serial_no=qc_serial_no,
        )


        return_order_item.additional_properties = d
        return return_order_item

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
