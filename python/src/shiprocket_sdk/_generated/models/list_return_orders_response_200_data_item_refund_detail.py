from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListReturnOrdersResponse200DataItemRefundDetail")



@_attrs_define
class ListReturnOrdersResponse200DataItemRefundDetail:
    """ 
        Attributes:
            return_reason (str | Unset):
     """

    return_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        return_reason = self.return_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if return_reason is not UNSET:
            field_dict["return_reason"] = return_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        return_reason = d.pop("return_reason", UNSET)

        list_return_orders_response_200_data_item_refund_detail = cls(
            return_reason=return_reason,
        )


        list_return_orders_response_200_data_item_refund_detail.additional_properties = d
        return list_return_orders_response_200_data_item_refund_detail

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
