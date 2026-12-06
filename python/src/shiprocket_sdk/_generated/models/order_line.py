from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OrderLine")



@_attrs_define
class OrderLine:
    """ 
        Attributes:
            id (int | Unset):
            order_id (int | Unset):
            product_id (int | Unset):
            name (str | Unset):
            sku (str | Unset):
            description (str | Unset):
            channel_order_product_id (str | Unset):
            channel_sku (str | Unset):
            hsn (str | Unset):
            model (None | str | Unset):
            manufacturer (None | str | Unset):
            brand (None | str | Unset):
            color (None | str | Unset):
            size (None | str | Unset):
            custom_field (str | Unset):
            custom_field_value (str | Unset):
            custom_field_value_string (str | Unset):
            weight (str | Unset):
            dimensions (str | Unset):
            price (str | Unset):
            cost (str | Unset):
            mrp (str | Unset):
            quantity (int | Unset):
            returnable_quantity (int | Unset):
            tax (float | Unset):
            status (int | Unset):
            net_total (str | Unset):
            discount (str | Unset):
            product_options (list[Any] | Unset):
            selling_price (int | Unset):
            tax_percentage (int | Unset):
            discount_including_tax (int | Unset):
            channel_category (str | Unset):
            packaging_material (str | Unset):
            additional_material (str | Unset):
            is_free_product (str | Unset):
     """

    id: int | Unset = UNSET
    order_id: int | Unset = UNSET
    product_id: int | Unset = UNSET
    name: str | Unset = UNSET
    sku: str | Unset = UNSET
    description: str | Unset = UNSET
    channel_order_product_id: str | Unset = UNSET
    channel_sku: str | Unset = UNSET
    hsn: str | Unset = UNSET
    model: None | str | Unset = UNSET
    manufacturer: None | str | Unset = UNSET
    brand: None | str | Unset = UNSET
    color: None | str | Unset = UNSET
    size: None | str | Unset = UNSET
    custom_field: str | Unset = UNSET
    custom_field_value: str | Unset = UNSET
    custom_field_value_string: str | Unset = UNSET
    weight: str | Unset = UNSET
    dimensions: str | Unset = UNSET
    price: str | Unset = UNSET
    cost: str | Unset = UNSET
    mrp: str | Unset = UNSET
    quantity: int | Unset = UNSET
    returnable_quantity: int | Unset = UNSET
    tax: float | Unset = UNSET
    status: int | Unset = UNSET
    net_total: str | Unset = UNSET
    discount: str | Unset = UNSET
    product_options: list[Any] | Unset = UNSET
    selling_price: int | Unset = UNSET
    tax_percentage: int | Unset = UNSET
    discount_including_tax: int | Unset = UNSET
    channel_category: str | Unset = UNSET
    packaging_material: str | Unset = UNSET
    additional_material: str | Unset = UNSET
    is_free_product: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        order_id = self.order_id

        product_id = self.product_id

        name = self.name

        sku = self.sku

        description = self.description

        channel_order_product_id = self.channel_order_product_id

        channel_sku = self.channel_sku

        hsn = self.hsn

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        manufacturer: None | str | Unset
        if isinstance(self.manufacturer, Unset):
            manufacturer = UNSET
        else:
            manufacturer = self.manufacturer

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        else:
            brand = self.brand

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        size: None | str | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        custom_field = self.custom_field

        custom_field_value = self.custom_field_value

        custom_field_value_string = self.custom_field_value_string

        weight = self.weight

        dimensions = self.dimensions

        price = self.price

        cost = self.cost

        mrp = self.mrp

        quantity = self.quantity

        returnable_quantity = self.returnable_quantity

        tax = self.tax

        status = self.status

        net_total = self.net_total

        discount = self.discount

        product_options: list[Any] | Unset = UNSET
        if not isinstance(self.product_options, Unset):
            product_options = self.product_options



        selling_price = self.selling_price

        tax_percentage = self.tax_percentage

        discount_including_tax = self.discount_including_tax

        channel_category = self.channel_category

        packaging_material = self.packaging_material

        additional_material = self.additional_material

        is_free_product = self.is_free_product


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if name is not UNSET:
            field_dict["name"] = name
        if sku is not UNSET:
            field_dict["sku"] = sku
        if description is not UNSET:
            field_dict["description"] = description
        if channel_order_product_id is not UNSET:
            field_dict["channel_order_product_id"] = channel_order_product_id
        if channel_sku is not UNSET:
            field_dict["channel_sku"] = channel_sku
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if model is not UNSET:
            field_dict["model"] = model
        if manufacturer is not UNSET:
            field_dict["manufacturer"] = manufacturer
        if brand is not UNSET:
            field_dict["brand"] = brand
        if color is not UNSET:
            field_dict["color"] = color
        if size is not UNSET:
            field_dict["size"] = size
        if custom_field is not UNSET:
            field_dict["custom_field"] = custom_field
        if custom_field_value is not UNSET:
            field_dict["custom_field_value"] = custom_field_value
        if custom_field_value_string is not UNSET:
            field_dict["custom_field_value_string"] = custom_field_value_string
        if weight is not UNSET:
            field_dict["weight"] = weight
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if price is not UNSET:
            field_dict["price"] = price
        if cost is not UNSET:
            field_dict["cost"] = cost
        if mrp is not UNSET:
            field_dict["mrp"] = mrp
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if returnable_quantity is not UNSET:
            field_dict["returnable_quantity"] = returnable_quantity
        if tax is not UNSET:
            field_dict["tax"] = tax
        if status is not UNSET:
            field_dict["status"] = status
        if net_total is not UNSET:
            field_dict["net_total"] = net_total
        if discount is not UNSET:
            field_dict["discount"] = discount
        if product_options is not UNSET:
            field_dict["product_options"] = product_options
        if selling_price is not UNSET:
            field_dict["selling_price"] = selling_price
        if tax_percentage is not UNSET:
            field_dict["tax_percentage"] = tax_percentage
        if discount_including_tax is not UNSET:
            field_dict["discount_including_tax"] = discount_including_tax
        if channel_category is not UNSET:
            field_dict["channel_category"] = channel_category
        if packaging_material is not UNSET:
            field_dict["packaging_material"] = packaging_material
        if additional_material is not UNSET:
            field_dict["additional_material"] = additional_material
        if is_free_product is not UNSET:
            field_dict["is_free_product"] = is_free_product

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        order_id = d.pop("order_id", UNSET)

        product_id = d.pop("product_id", UNSET)

        name = d.pop("name", UNSET)

        sku = d.pop("sku", UNSET)

        description = d.pop("description", UNSET)

        channel_order_product_id = d.pop("channel_order_product_id", UNSET)

        channel_sku = d.pop("channel_sku", UNSET)

        hsn = d.pop("hsn", UNSET)

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))


        def _parse_manufacturer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        manufacturer = _parse_manufacturer(d.pop("manufacturer", UNSET))


        def _parse_brand(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        def _parse_size(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        size = _parse_size(d.pop("size", UNSET))


        custom_field = d.pop("custom_field", UNSET)

        custom_field_value = d.pop("custom_field_value", UNSET)

        custom_field_value_string = d.pop("custom_field_value_string", UNSET)

        weight = d.pop("weight", UNSET)

        dimensions = d.pop("dimensions", UNSET)

        price = d.pop("price", UNSET)

        cost = d.pop("cost", UNSET)

        mrp = d.pop("mrp", UNSET)

        quantity = d.pop("quantity", UNSET)

        returnable_quantity = d.pop("returnable_quantity", UNSET)

        tax = d.pop("tax", UNSET)

        status = d.pop("status", UNSET)

        net_total = d.pop("net_total", UNSET)

        discount = d.pop("discount", UNSET)

        product_options = cast(list[Any], d.pop("product_options", UNSET))


        selling_price = d.pop("selling_price", UNSET)

        tax_percentage = d.pop("tax_percentage", UNSET)

        discount_including_tax = d.pop("discount_including_tax", UNSET)

        channel_category = d.pop("channel_category", UNSET)

        packaging_material = d.pop("packaging_material", UNSET)

        additional_material = d.pop("additional_material", UNSET)

        is_free_product = d.pop("is_free_product", UNSET)

        order_line = cls(
            id=id,
            order_id=order_id,
            product_id=product_id,
            name=name,
            sku=sku,
            description=description,
            channel_order_product_id=channel_order_product_id,
            channel_sku=channel_sku,
            hsn=hsn,
            model=model,
            manufacturer=manufacturer,
            brand=brand,
            color=color,
            size=size,
            custom_field=custom_field,
            custom_field_value=custom_field_value,
            custom_field_value_string=custom_field_value_string,
            weight=weight,
            dimensions=dimensions,
            price=price,
            cost=cost,
            mrp=mrp,
            quantity=quantity,
            returnable_quantity=returnable_quantity,
            tax=tax,
            status=status,
            net_total=net_total,
            discount=discount,
            product_options=product_options,
            selling_price=selling_price,
            tax_percentage=tax_percentage,
            discount_including_tax=discount_including_tax,
            channel_category=channel_category,
            packaging_material=packaging_material,
            additional_material=additional_material,
            is_free_product=is_free_product,
        )


        order_line.additional_properties = d
        return order_line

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
