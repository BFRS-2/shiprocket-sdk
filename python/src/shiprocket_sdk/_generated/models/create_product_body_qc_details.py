from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateProductBodyQcDetails")



@_attrs_define
class CreateProductBodyQcDetails:
    """ Quality-check details to register with the product. `product_image` is always required and `serial_no` cannot be
    sent together with `product_imei`.

        Attributes:
            product_image (str): URL of the product image the pickup agent will cross-check against the actual product
                received from the buyer. Mandatory for all QC products (required when qc_details is sent).
            brand (str | Unset): The pickup agent will cross-check the provided brand name visible on the item(s) or its
                packaging.
            color (str | Unset): The pickup agent will cross-check the shared product colour with the actual product
                received from the buyer.
            size (str | Unset): The pickup agent will cross-check the shared product size with the size on the label/tag.
            product_imei (str | Unset): The 15-digit IMEI of the device, displayed on the screen, on the box or at the back
                of the appliance. Cannot be sent together with serial_no.
            serial_no (str | Unset): The serial number (SN): a unique alphanumeric value assigned to each individual
                product. Cannot be sent together with product_imei.
            ean_barcode (str | Unset): QC EAN barcode.
            check_damaged_product (bool | Unset): Whether to check for damaged product during QC.
     """

    product_image: str
    brand: str | Unset = UNSET
    color: str | Unset = UNSET
    size: str | Unset = UNSET
    product_imei: str | Unset = UNSET
    serial_no: str | Unset = UNSET
    ean_barcode: str | Unset = UNSET
    check_damaged_product: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        product_image = self.product_image

        brand = self.brand

        color = self.color

        size = self.size

        product_imei = self.product_imei

        serial_no = self.serial_no

        ean_barcode = self.ean_barcode

        check_damaged_product = self.check_damaged_product


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "product_image": product_image,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand
        if color is not UNSET:
            field_dict["color"] = color
        if size is not UNSET:
            field_dict["size"] = size
        if product_imei is not UNSET:
            field_dict["product_imei"] = product_imei
        if serial_no is not UNSET:
            field_dict["serial_no"] = serial_no
        if ean_barcode is not UNSET:
            field_dict["ean_barcode"] = ean_barcode
        if check_damaged_product is not UNSET:
            field_dict["check_damaged_product"] = check_damaged_product

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_image = d.pop("product_image")

        brand = d.pop("brand", UNSET)

        color = d.pop("color", UNSET)

        size = d.pop("size", UNSET)

        product_imei = d.pop("product_imei", UNSET)

        serial_no = d.pop("serial_no", UNSET)

        ean_barcode = d.pop("ean_barcode", UNSET)

        check_damaged_product = d.pop("check_damaged_product", UNSET)

        create_product_body_qc_details = cls(
            product_image=product_image,
            brand=brand,
            color=color,
            size=size,
            product_imei=product_imei,
            serial_no=serial_no,
            ean_barcode=ean_barcode,
            check_damaged_product=check_damaged_product,
        )


        create_product_body_qc_details.additional_properties = d
        return create_product_body_qc_details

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
