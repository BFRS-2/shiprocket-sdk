from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ConvertToQcProductBody")



@_attrs_define
class ConvertToQcProductBody:
    """ 
        Attributes:
            sku (str): Stock Keeping Unit or the identification unit of an individual product (generally alphanumeric).
                Required; must be a SKU of your catalogue.
            product_image (str): QC reference image: an absolute URL, or the image file itself (png, jpg or jpeg) when you
                send the request as `multipart/form-data`. The literal string `null` is rejected.
            brand_box (bool | Unset): Whether the original brand box must be present when the pickup agent collects the
                item. true or false.
            brand (str | Unset): The pickup agent will cross-check the provided brand name visible on the item(s) or its
                packaging. Required when the brand check is enabled in your account's QC settings and nothing is stored yet.
            color (str | Unset): The pickup agent will cross-check the shared product colour with the actual product
                received from the buyer. Required when the colour check is enabled in your account's QC settings and nothing is
                stored yet.
            size (str | Unset): The pickup agent will cross-check the shared product size with the size on the label/tag.
                Required when the size check is enabled in your account's QC settings and nothing is stored yet.
            serial_no (str | Unset): The serial number (SN): a unique alphanumeric value assigned to each individual
                product. Required when the serial-number check is enabled in your account's QC settings and nothing is stored
                yet.
            check_damaged_product (bool | Unset): Whether the QC agent must check for damage; stored as 1/0 via boolean
                parsing. When qc_check_damaged_product is enabled the stored value is not merged in, so a falsy or missing value
                fails validation unless the stored value is already truthy.
            ean_barcode (str | Unset): EAN barcode of the product. Required when your account's quality-check settings ask
                for it and nothing is stored yet.
            product_imei (str | Unset): The 15-digit IMEI of the device, displayed on the screen, on the box or at the back
                of the appliance.
            brand_tag (bool | Unset): Send `true` when the brand tag must be present. Required when your account's quality-
                check settings ask for it and nothing is stored yet.
            used_check (bool | Unset): Send `true` when the product must be checked for prior use. Required when your
                account's quality-check settings ask for it and nothing is stored yet.
            sealtag_check (bool | Unset): Send `true` when the seal tag must be intact. This is the key checked when your
                account's quality-check settings ask for it and a quality-check record already exists for the SKU.
            seal_tag (str | Unset): Seal-tag detail for the check. Send this one, rather than `sealtag_check`, when your
                account's quality-check settings ask for it and no quality-check record exists yet for the SKU.
            instructions (str | Unset): Free-text instructions for the person doing the check.
     """

    sku: str
    product_image: str
    brand_box: bool | Unset = UNSET
    brand: str | Unset = UNSET
    color: str | Unset = UNSET
    size: str | Unset = UNSET
    serial_no: str | Unset = UNSET
    check_damaged_product: bool | Unset = UNSET
    ean_barcode: str | Unset = UNSET
    product_imei: str | Unset = UNSET
    brand_tag: bool | Unset = UNSET
    used_check: bool | Unset = UNSET
    sealtag_check: bool | Unset = UNSET
    seal_tag: str | Unset = UNSET
    instructions: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        product_image = self.product_image

        brand_box = self.brand_box

        brand = self.brand

        color = self.color

        size = self.size

        serial_no = self.serial_no

        check_damaged_product = self.check_damaged_product

        ean_barcode = self.ean_barcode

        product_imei = self.product_imei

        brand_tag = self.brand_tag

        used_check = self.used_check

        sealtag_check = self.sealtag_check

        seal_tag = self.seal_tag

        instructions = self.instructions


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sku": sku,
            "product_image": product_image,
        })
        if brand_box is not UNSET:
            field_dict["brand_box"] = brand_box
        if brand is not UNSET:
            field_dict["brand"] = brand
        if color is not UNSET:
            field_dict["color"] = color
        if size is not UNSET:
            field_dict["size"] = size
        if serial_no is not UNSET:
            field_dict["serial_no"] = serial_no
        if check_damaged_product is not UNSET:
            field_dict["check_damaged_product"] = check_damaged_product
        if ean_barcode is not UNSET:
            field_dict["ean_barcode"] = ean_barcode
        if product_imei is not UNSET:
            field_dict["product_imei"] = product_imei
        if brand_tag is not UNSET:
            field_dict["brand_tag"] = brand_tag
        if used_check is not UNSET:
            field_dict["used_check"] = used_check
        if sealtag_check is not UNSET:
            field_dict["sealtag_check"] = sealtag_check
        if seal_tag is not UNSET:
            field_dict["seal_tag"] = seal_tag
        if instructions is not UNSET:
            field_dict["instructions"] = instructions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sku = d.pop("sku")

        product_image = d.pop("product_image")

        brand_box = d.pop("brand_box", UNSET)

        brand = d.pop("brand", UNSET)

        color = d.pop("color", UNSET)

        size = d.pop("size", UNSET)

        serial_no = d.pop("serial_no", UNSET)

        check_damaged_product = d.pop("check_damaged_product", UNSET)

        ean_barcode = d.pop("ean_barcode", UNSET)

        product_imei = d.pop("product_imei", UNSET)

        brand_tag = d.pop("brand_tag", UNSET)

        used_check = d.pop("used_check", UNSET)

        sealtag_check = d.pop("sealtag_check", UNSET)

        seal_tag = d.pop("seal_tag", UNSET)

        instructions = d.pop("instructions", UNSET)

        convert_to_qc_product_body = cls(
            sku=sku,
            product_image=product_image,
            brand_box=brand_box,
            brand=brand,
            color=color,
            size=size,
            serial_no=serial_no,
            check_damaged_product=check_damaged_product,
            ean_barcode=ean_barcode,
            product_imei=product_imei,
            brand_tag=brand_tag,
            used_check=used_check,
            sealtag_check=sealtag_check,
            seal_tag=seal_tag,
            instructions=instructions,
        )


        convert_to_qc_product_body.additional_properties = d
        return convert_to_qc_product_body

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
