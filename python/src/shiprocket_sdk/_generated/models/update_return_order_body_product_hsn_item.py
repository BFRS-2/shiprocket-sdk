from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateReturnOrderBodyProductHsnItem")



@_attrs_define
class UpdateReturnOrderBodyProductHsnItem:
    """ 
        Attributes:
            id (int | Unset): Order product id.
            hsn (str | Unset): HSN code; for international orders must be numeric and of the required HSN length.
            description (str | Unset): Product description; validated for allowed characters.
            prod_name (str | Unset): Product name.
            tax (float | Unset): Tax percentage for the line item (eBay IGST pricing).
            tax_percentage (float | Unset): Tax percentage for line-item update. Applied when line items are updated; may
                depend on your account settings.
            channel_sku (str | Unset): Channel SKU (eBay).
            hts_code (str | Unset): HTS code for international shipments.
            sku (str | Unset): Product SKU; must be unique across items when line items are updated.
            product_name (str | Unset): Product name for line-item update. Applied when line items are updated; may depend
                on your account settings.
            unit_price (float | Unset): Unit price for line-item update. Applied when line items are updated; may depend on
                your account settings.
            quantity (float | Unset): Quantity for line-item update. Applied when line items are updated; may depend on your
                account settings.
            product_discount (float | Unset): Per-unit discount for line-item update. Applied when line items are updated;
                may depend on your account settings.
     """

    id: int | Unset = UNSET
    hsn: str | Unset = UNSET
    description: str | Unset = UNSET
    prod_name: str | Unset = UNSET
    tax: float | Unset = UNSET
    tax_percentage: float | Unset = UNSET
    channel_sku: str | Unset = UNSET
    hts_code: str | Unset = UNSET
    sku: str | Unset = UNSET
    product_name: str | Unset = UNSET
    unit_price: float | Unset = UNSET
    quantity: float | Unset = UNSET
    product_discount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        hsn = self.hsn

        description = self.description

        prod_name = self.prod_name

        tax = self.tax

        tax_percentage = self.tax_percentage

        channel_sku = self.channel_sku

        hts_code = self.hts_code

        sku = self.sku

        product_name = self.product_name

        unit_price = self.unit_price

        quantity = self.quantity

        product_discount = self.product_discount


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if description is not UNSET:
            field_dict["description"] = description
        if prod_name is not UNSET:
            field_dict["prod_name"] = prod_name
        if tax is not UNSET:
            field_dict["tax"] = tax
        if tax_percentage is not UNSET:
            field_dict["tax_percentage"] = tax_percentage
        if channel_sku is not UNSET:
            field_dict["channel_sku"] = channel_sku
        if hts_code is not UNSET:
            field_dict["hts_code"] = hts_code
        if sku is not UNSET:
            field_dict["sku"] = sku
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if product_discount is not UNSET:
            field_dict["productDiscount"] = product_discount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        hsn = d.pop("hsn", UNSET)

        description = d.pop("description", UNSET)

        prod_name = d.pop("prod_name", UNSET)

        tax = d.pop("tax", UNSET)

        tax_percentage = d.pop("tax_percentage", UNSET)

        channel_sku = d.pop("channel_sku", UNSET)

        hts_code = d.pop("hts_code", UNSET)

        sku = d.pop("sku", UNSET)

        product_name = d.pop("productName", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        quantity = d.pop("quantity", UNSET)

        product_discount = d.pop("productDiscount", UNSET)

        update_return_order_body_product_hsn_item = cls(
            id=id,
            hsn=hsn,
            description=description,
            prod_name=prod_name,
            tax=tax,
            tax_percentage=tax_percentage,
            channel_sku=channel_sku,
            hts_code=hts_code,
            sku=sku,
            product_name=product_name,
            unit_price=unit_price,
            quantity=quantity,
            product_discount=product_discount,
        )


        update_return_order_body_product_hsn_item.additional_properties = d
        return update_return_order_body_product_hsn_item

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
