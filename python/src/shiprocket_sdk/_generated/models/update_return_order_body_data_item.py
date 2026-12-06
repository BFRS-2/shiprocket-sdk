from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateReturnOrderBodyDataItem")



@_attrs_define
class UpdateReturnOrderBodyDataItem:
    """ 
        Attributes:
            order_product_id (int | Unset): Order product id whose IMEI custom field is updated.
            imei (str | Unset): IMEI value to store as a custom_field_value.
     """

    order_product_id: int | Unset = UNSET
    imei: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_product_id = self.order_product_id

        imei = self.imei


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order_product_id is not UNSET:
            field_dict["order_product_id"] = order_product_id
        if imei is not UNSET:
            field_dict["imei"] = imei

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_product_id = d.pop("order_product_id", UNSET)

        imei = d.pop("imei", UNSET)

        update_return_order_body_data_item = cls(
            order_product_id=order_product_id,
            imei=imei,
        )


        update_return_order_body_data_item.additional_properties = d
        return update_return_order_body_data_item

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
