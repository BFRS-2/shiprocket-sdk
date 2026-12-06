from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListReturnOrdersResponse200DataItemProductsItem")



@_attrs_define
class ListReturnOrdersResponse200DataItemProductsItem:
    """ 
        Attributes:
            id (int | Unset):
            name (str | Unset):
            channel_sku (str | Unset):
            channel_order_product_id (str | Unset):
            quantity (int | Unset):
            product_id (int | Unset):
            sku (str | Unset):
            custom_field (str | Unset):
            custom_field_value (list[str] | str | Unset):
            status (str | Unset):
            hsn (str | Unset):
            channel_product_id (str | Unset):
     """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    channel_sku: str | Unset = UNSET
    channel_order_product_id: str | Unset = UNSET
    quantity: int | Unset = UNSET
    product_id: int | Unset = UNSET
    sku: str | Unset = UNSET
    custom_field: str | Unset = UNSET
    custom_field_value: list[str] | str | Unset = UNSET
    status: str | Unset = UNSET
    hsn: str | Unset = UNSET
    channel_product_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        channel_sku = self.channel_sku

        channel_order_product_id = self.channel_order_product_id

        quantity = self.quantity

        product_id = self.product_id

        sku = self.sku

        custom_field = self.custom_field

        custom_field_value: list[str] | str | Unset
        if isinstance(self.custom_field_value, Unset):
            custom_field_value = UNSET
        elif isinstance(self.custom_field_value, list):
            custom_field_value = self.custom_field_value


        else:
            custom_field_value = self.custom_field_value

        status = self.status

        hsn = self.hsn

        channel_product_id = self.channel_product_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if channel_sku is not UNSET:
            field_dict["channel_sku"] = channel_sku
        if channel_order_product_id is not UNSET:
            field_dict["channel_order_product_id"] = channel_order_product_id
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if custom_field is not UNSET:
            field_dict["custom_field"] = custom_field
        if custom_field_value is not UNSET:
            field_dict["custom_field_value"] = custom_field_value
        if status is not UNSET:
            field_dict["status"] = status
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if channel_product_id is not UNSET:
            field_dict["channel_product_id"] = channel_product_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        channel_sku = d.pop("channel_sku", UNSET)

        channel_order_product_id = d.pop("channel_order_product_id", UNSET)

        quantity = d.pop("quantity", UNSET)

        product_id = d.pop("product_id", UNSET)

        sku = d.pop("sku", UNSET)

        custom_field = d.pop("custom_field", UNSET)

        def _parse_custom_field_value(data: object) -> list[str] | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                custom_field_value_type_0 = cast(list[str], data)

                return custom_field_value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | str | Unset, data)

        custom_field_value = _parse_custom_field_value(d.pop("custom_field_value", UNSET))


        status = d.pop("status", UNSET)

        hsn = d.pop("hsn", UNSET)

        channel_product_id = d.pop("channel_product_id", UNSET)

        list_return_orders_response_200_data_item_products_item = cls(
            id=id,
            name=name,
            channel_sku=channel_sku,
            channel_order_product_id=channel_order_product_id,
            quantity=quantity,
            product_id=product_id,
            sku=sku,
            custom_field=custom_field,
            custom_field_value=custom_field_value,
            status=status,
            hsn=hsn,
            channel_product_id=channel_product_id,
        )


        list_return_orders_response_200_data_item_products_item.additional_properties = d
        return list_return_orders_response_200_data_item_products_item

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
