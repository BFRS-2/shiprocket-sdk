from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_products_response_200_data_item_status import check_list_products_response_200_data_item_status
from ..models.list_products_response_200_data_item_status import ListProductsResponse200DataItemStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListProductsResponse200DataItem")



@_attrs_define
class ListProductsResponse200DataItem:
    """ 
        Attributes:
            id (int | Unset): Product ID.
            sku (str | Unset): Product SKU.
            hsn (str | Unset): HSN code; empty string when not set.
            name (str | Unset): Product name.
            description (str | Unset): Product description; empty string when null.
            category_code (str | Unset): Category code; falls back to the company's first category code when unset.
            category_name (str | Unset): Category name; falls back to the company's first category when unset.
            category_tax_code (str | Unset): Tax code of the linked category; empty string when unset.
            image (str | Unset): Product image URL; empty string when none.
            weight (str | Unset): Weight formatted as '<n> Kg'; '0.5 Kg' when null.
            size (str | Unset): Product size; empty string when null.
            cost_price (str | Unset): Cost price; '0.00' when null.
            mrp (str | Unset): MRP; '0.00' when null.
            tax_code (Any | Unset): Resolved tax class; 0 when the class is 'default'.
            low_stock (Any | Unset): Low-stock threshold; empty string when null.
            ean (str | Unset): EAN; empty string when null.
            upc (str | Unset): UPC; empty string when null.
            isbn (str | Unset): ISBN; empty string when null.
            created_at (str | Unset): Creation time formatted as 'j M Y h:i A'.
            updated_at (str | Unset): Last update time formatted as 'j M Y h:i A'.
            quantity (Any | Unset): Available inventory quantity; '0' when no inventory has been recorded.
            color (str | Unset): Product color; empty string when null.
            brand (str | Unset): Product brand; empty string when null.
            dimensions (str | Unset): Formatted 'L x W x H cm'; combos always '10 x 10 x 10 cm'.
            status (ListProductsResponse200DataItemStatus | Unset): ACTIVE when status is 1, otherwise INACTIVE.
            type_ (str | Unset): Product type.
            product_type (str | Unset): Resolved product type; in fbs=1 mode this is 'product' or 'packaging'.
            is_dropship (bool | Unset): Intended to be true when the product has a dropship seller, but because of a known
                defect it is effectively always false.
     """

    id: int | Unset = UNSET
    sku: str | Unset = UNSET
    hsn: str | Unset = UNSET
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
    tax_code: Any | Unset = UNSET
    low_stock: Any | Unset = UNSET
    ean: str | Unset = UNSET
    upc: str | Unset = UNSET
    isbn: str | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    quantity: Any | Unset = UNSET
    color: str | Unset = UNSET
    brand: str | Unset = UNSET
    dimensions: str | Unset = UNSET
    status: ListProductsResponse200DataItemStatus | Unset = UNSET
    type_: str | Unset = UNSET
    product_type: str | Unset = UNSET
    is_dropship: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sku = self.sku

        hsn = self.hsn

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

        low_stock = self.low_stock

        ean = self.ean

        upc = self.upc

        isbn = self.isbn

        created_at = self.created_at

        updated_at = self.updated_at

        quantity = self.quantity

        color = self.color

        brand = self.brand

        dimensions = self.dimensions

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        type_ = self.type_

        product_type = self.product_type

        is_dropship = self.is_dropship


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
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
        if type_ is not UNSET:
            field_dict["type"] = type_
        if product_type is not UNSET:
            field_dict["product_type"] = product_type
        if is_dropship is not UNSET:
            field_dict["is_dropship"] = is_dropship

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        sku = d.pop("sku", UNSET)

        hsn = d.pop("hsn", UNSET)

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

        low_stock = d.pop("low_stock", UNSET)

        ean = d.pop("ean", UNSET)

        upc = d.pop("upc", UNSET)

        isbn = d.pop("isbn", UNSET)

        created_at = d.pop("created_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        quantity = d.pop("quantity", UNSET)

        color = d.pop("color", UNSET)

        brand = d.pop("brand", UNSET)

        dimensions = d.pop("dimensions", UNSET)

        _status = d.pop("status", UNSET)
        status: ListProductsResponse200DataItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_list_products_response_200_data_item_status(_status)




        type_ = d.pop("type", UNSET)

        product_type = d.pop("product_type", UNSET)

        is_dropship = d.pop("is_dropship", UNSET)

        list_products_response_200_data_item = cls(
            id=id,
            sku=sku,
            hsn=hsn,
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
            type_=type_,
            product_type=product_type,
            is_dropship=is_dropship,
        )


        list_products_response_200_data_item.additional_properties = d
        return list_products_response_200_data_item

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
