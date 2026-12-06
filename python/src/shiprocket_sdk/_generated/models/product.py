from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.product_is_combo import check_product_is_combo
from ..models.product_is_combo import ProductIsCombo
from ..models.product_status import check_product_status
from ..models.product_status import ProductStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="Product")



@_attrs_define
class Product:
    """ 
        Attributes:
            id (int | Unset): Product id.
            sku (str | Unset): Seller SKU code.
            name (str | Unset): Product name.
            description (str | Unset): Product description; empty string when null.
            category_code (str | Unset): Category code; empty string when null.
            category_name (str | Unset): Name of the company's matching category; empty string when none.
            category_tax_code (str | Unset): When the matched category has a tax_code, this returns the product's effective
                tax_code (same value as `tax_code`, not the category's own value); empty string otherwise.
            image (str | Unset): Product image URL (image_url); empty string when none.
            weight (str | Unset): Product weight; empty string when null.
            size (str | Unset): Product size; empty string when null.
            cost_price (str | Unset): Cost price; empty string when null.
            mrp (str | Unset): Maximum retail price; empty string when null.
            tax_code (str | Unset): Effective tax code: the product's own tax code, or its category's tax code when the
                product has none; empty string when both are missing.
            low_stock (int | str | Unset): Low stock threshold; empty string when null.
            ean (str | Unset): EAN barcode; empty string when null.
            upc (str | Unset): UPC barcode; empty string when null.
            isbn (str | Unset): ISBN; empty string when null.
            created_at (str | Unset): Creation timestamp formatted as 'j M Y h:i A' (e.g. 4 Jan 2017 07:31 PM); empty string
                when null.
            updated_at (str | Unset): Last update timestamp formatted as 'j M Y h:i A'; empty string when null.
            quantity (int | str | Unset): Available inventory quantity; string '0' when no inventory has been recorded.
            color (str | Unset): Product color; empty string when null.
            brand (str | Unset): Product brand; empty string when null.
            dimensions (str | Unset): Formatted as 'length x width x height'.
            status (ProductStatus | Unset): ACTIVE when the product is active, otherwise INACTIVE. Inactive products are
                returned, not filtered out.
            is_combo (ProductIsCombo | Unset): 1 when product type is Combo, else 0.
            is_dropship (bool | Unset): Intended to be true when the product has a dropship seller, but because of a known
                defect it is effectively always false.
     """

    id: int | Unset = UNSET
    sku: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    category_code: str | Unset = UNSET
    category_name: str | Unset = UNSET
    category_tax_code: str | Unset = UNSET
    image: str | Unset = UNSET
    weight: str | Unset = UNSET
    size: str | Unset = UNSET
    cost_price: str | Unset = UNSET
    mrp: str | Unset = UNSET
    tax_code: str | Unset = UNSET
    low_stock: int | str | Unset = UNSET
    ean: str | Unset = UNSET
    upc: str | Unset = UNSET
    isbn: str | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    quantity: int | str | Unset = UNSET
    color: str | Unset = UNSET
    brand: str | Unset = UNSET
    dimensions: str | Unset = UNSET
    status: ProductStatus | Unset = UNSET
    is_combo: ProductIsCombo | Unset = UNSET
    is_dropship: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sku = self.sku

        name = self.name

        description = self.description

        category_code = self.category_code

        category_name = self.category_name

        category_tax_code = self.category_tax_code

        image = self.image

        weight = self.weight

        size = self.size

        cost_price = self.cost_price

        mrp = self.mrp

        tax_code = self.tax_code

        low_stock: int | str | Unset
        if isinstance(self.low_stock, Unset):
            low_stock = UNSET
        else:
            low_stock = self.low_stock

        ean = self.ean

        upc = self.upc

        isbn = self.isbn

        created_at = self.created_at

        updated_at = self.updated_at

        quantity: int | str | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        color = self.color

        brand = self.brand

        dimensions = self.dimensions

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        is_combo: int | Unset = UNSET
        if not isinstance(self.is_combo, Unset):
            is_combo = self.is_combo


        is_dropship = self.is_dropship


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if category_code is not UNSET:
            field_dict["category_code"] = category_code
        if category_name is not UNSET:
            field_dict["category_name"] = category_name
        if category_tax_code is not UNSET:
            field_dict["category_tax_code"] = category_tax_code
        if image is not UNSET:
            field_dict["image"] = image
        if weight is not UNSET:
            field_dict["weight"] = weight
        if size is not UNSET:
            field_dict["size"] = size
        if cost_price is not UNSET:
            field_dict["cost_price"] = cost_price
        if mrp is not UNSET:
            field_dict["mrp"] = mrp
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if low_stock is not UNSET:
            field_dict["low_stock"] = low_stock
        if ean is not UNSET:
            field_dict["ean"] = ean
        if upc is not UNSET:
            field_dict["upc"] = upc
        if isbn is not UNSET:
            field_dict["isbn"] = isbn
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if color is not UNSET:
            field_dict["color"] = color
        if brand is not UNSET:
            field_dict["brand"] = brand
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if status is not UNSET:
            field_dict["status"] = status
        if is_combo is not UNSET:
            field_dict["is_combo"] = is_combo
        if is_dropship is not UNSET:
            field_dict["is_dropship"] = is_dropship

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        sku = d.pop("sku", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        category_code = d.pop("category_code", UNSET)

        category_name = d.pop("category_name", UNSET)

        category_tax_code = d.pop("category_tax_code", UNSET)

        image = d.pop("image", UNSET)

        weight = d.pop("weight", UNSET)

        size = d.pop("size", UNSET)

        cost_price = d.pop("cost_price", UNSET)

        mrp = d.pop("mrp", UNSET)

        tax_code = d.pop("tax_code", UNSET)

        def _parse_low_stock(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        low_stock = _parse_low_stock(d.pop("low_stock", UNSET))


        ean = d.pop("ean", UNSET)

        upc = d.pop("upc", UNSET)

        isbn = d.pop("isbn", UNSET)

        created_at = d.pop("created_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        def _parse_quantity(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))


        color = d.pop("color", UNSET)

        brand = d.pop("brand", UNSET)

        dimensions = d.pop("dimensions", UNSET)

        _status = d.pop("status", UNSET)
        status: ProductStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_product_status(_status)




        _is_combo = d.pop("is_combo", UNSET)
        is_combo: ProductIsCombo | Unset
        if isinstance(_is_combo,  Unset):
            is_combo = UNSET
        else:
            is_combo = check_product_is_combo(_is_combo)




        is_dropship = d.pop("is_dropship", UNSET)

        product = cls(
            id=id,
            sku=sku,
            name=name,
            description=description,
            category_code=category_code,
            category_name=category_name,
            category_tax_code=category_tax_code,
            image=image,
            weight=weight,
            size=size,
            cost_price=cost_price,
            mrp=mrp,
            tax_code=tax_code,
            low_stock=low_stock,
            ean=ean,
            upc=upc,
            isbn=isbn,
            created_at=created_at,
            updated_at=updated_at,
            quantity=quantity,
            color=color,
            brand=brand,
            dimensions=dimensions,
            status=status,
            is_combo=is_combo,
            is_dropship=is_dropship,
        )


        product.additional_properties = d
        return product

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
