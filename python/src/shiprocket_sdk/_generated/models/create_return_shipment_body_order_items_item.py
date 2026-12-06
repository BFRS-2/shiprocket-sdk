from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateReturnShipmentBodyOrderItemsItem")



@_attrs_define
class CreateReturnShipmentBodyOrderItemsItem:
    """ 
        Attributes:
            sku (str): The sku id of the product. Required; 1 to 70 characters. A SKU that is not in your catalogue is
                created as a product.
            units (int): No of units that are to be returned. Required; a number of at least 1.
            selling_price (float): The selling price per unit in Rupee. Inclusive of GST. Required; numeric.
            name (str): Name of the product. Required; max 255 characters.
            hsn (str | Unset): Harmonised System Nomenclature code. Used to determine the category of taxation the goods
                fall under. Digits only, 1 to 15 digits; send it as a string so leading zeros are kept.
            discount (float | Unset): The discount amount in Rupee. Inclusive of tax.
            tax (float | Unset): Item tax. Used for the tax and unit-price calculation only when inventory sync is off; with
                inventory sync on, tax is recomputed from the catalogue and the value you send is not kept.
            brand (str | Unset): Item brand (Hybris-channel forward-order flow).
            qc_enable (bool | Unset): If True, QC will be performed for that product (QC is performed only for a single SKU
                per order). Accepts true/false or 1/0. Quality check must be enabled on your account.
            qc_product_image (str | Unset): If qc_enable is set True, then the product image URL should be passed in this
                parameter (only png/jpg format supported). It must be a valid URL and is required when the SKU has no quality-
                check record yet.
            qc_brand (str | Unset): The brand of the product, for the pickup agent to verify during the quality check.
                Accepted only when the brand check is enabled in your account's QC settings (400 otherwise).
            qc_color (str | Unset): The color of the product, for the pickup agent to verify during the quality check. Read
                only for items with `qc_enable` set; it is then accepted only when the colour check is enabled in your QC
                settings (400 otherwise).
            qc_ean_barcode (str | Unset): EAN/Barcode of the product, for the pickup agent to verify during the quality
                check. Accepted only when the barcode check is enabled in your account's QC settings (400 otherwise).
            qc_product_imei (str | Unset): IMEI of the device, for the pickup agent to verify during the quality check.
                Accepted only when the IMEI check is enabled in your account's QC settings (400 otherwise).
            qc_product_name (str | Unset): If qc_enable is set True, then the product name should be passed in this
                parameter.
            qc_serial_no (str | Unset): The serial number of the product, for the pickup agent to verify during the quality
                check. Accepted only when the serial-number check is enabled in your account's QC settings (400 otherwise).
            qc_size (str | Unset): The size of the product, for the pickup agent to verify during the quality check.
                Accepted only when the size check is enabled in your account's QC settings (400 otherwise).
     """

    sku: str
    units: int
    selling_price: float
    name: str
    hsn: str | Unset = UNSET
    discount: float | Unset = UNSET
    tax: float | Unset = UNSET
    brand: str | Unset = UNSET
    qc_enable: bool | Unset = UNSET
    qc_product_image: str | Unset = UNSET
    qc_brand: str | Unset = UNSET
    qc_color: str | Unset = UNSET
    qc_ean_barcode: str | Unset = UNSET
    qc_product_imei: str | Unset = UNSET
    qc_product_name: str | Unset = UNSET
    qc_serial_no: str | Unset = UNSET
    qc_size: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        units = self.units

        selling_price = self.selling_price

        name = self.name

        hsn = self.hsn

        discount = self.discount

        tax = self.tax

        brand = self.brand

        qc_enable = self.qc_enable

        qc_product_image = self.qc_product_image

        qc_brand = self.qc_brand

        qc_color = self.qc_color

        qc_ean_barcode = self.qc_ean_barcode

        qc_product_imei = self.qc_product_imei

        qc_product_name = self.qc_product_name

        qc_serial_no = self.qc_serial_no

        qc_size = self.qc_size


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sku": sku,
            "units": units,
            "selling_price": selling_price,
            "name": name,
        })
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if discount is not UNSET:
            field_dict["discount"] = discount
        if tax is not UNSET:
            field_dict["tax"] = tax
        if brand is not UNSET:
            field_dict["brand"] = brand
        if qc_enable is not UNSET:
            field_dict["qc_enable"] = qc_enable
        if qc_product_image is not UNSET:
            field_dict["qc_product_image"] = qc_product_image
        if qc_brand is not UNSET:
            field_dict["qc_brand"] = qc_brand
        if qc_color is not UNSET:
            field_dict["qc_color"] = qc_color
        if qc_ean_barcode is not UNSET:
            field_dict["qc_ean_barcode"] = qc_ean_barcode
        if qc_product_imei is not UNSET:
            field_dict["qc_product_imei"] = qc_product_imei
        if qc_product_name is not UNSET:
            field_dict["qc_product_name"] = qc_product_name
        if qc_serial_no is not UNSET:
            field_dict["qc_serial_no"] = qc_serial_no
        if qc_size is not UNSET:
            field_dict["qc_size"] = qc_size

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sku = d.pop("sku")

        units = d.pop("units")

        selling_price = d.pop("selling_price")

        name = d.pop("name")

        hsn = d.pop("hsn", UNSET)

        discount = d.pop("discount", UNSET)

        tax = d.pop("tax", UNSET)

        brand = d.pop("brand", UNSET)

        qc_enable = d.pop("qc_enable", UNSET)

        qc_product_image = d.pop("qc_product_image", UNSET)

        qc_brand = d.pop("qc_brand", UNSET)

        qc_color = d.pop("qc_color", UNSET)

        qc_ean_barcode = d.pop("qc_ean_barcode", UNSET)

        qc_product_imei = d.pop("qc_product_imei", UNSET)

        qc_product_name = d.pop("qc_product_name", UNSET)

        qc_serial_no = d.pop("qc_serial_no", UNSET)

        qc_size = d.pop("qc_size", UNSET)

        create_return_shipment_body_order_items_item = cls(
            sku=sku,
            units=units,
            selling_price=selling_price,
            name=name,
            hsn=hsn,
            discount=discount,
            tax=tax,
            brand=brand,
            qc_enable=qc_enable,
            qc_product_image=qc_product_image,
            qc_brand=qc_brand,
            qc_color=qc_color,
            qc_ean_barcode=qc_ean_barcode,
            qc_product_imei=qc_product_imei,
            qc_product_name=qc_product_name,
            qc_serial_no=qc_serial_no,
            qc_size=qc_size,
        )


        create_return_shipment_body_order_items_item.additional_properties = d
        return create_return_shipment_body_order_items_item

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
