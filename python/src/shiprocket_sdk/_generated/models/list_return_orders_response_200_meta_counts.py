from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListReturnOrdersResponse200MetaCounts")



@_attrs_define
class ListReturnOrdersResponse200MetaCounts:
    """ 
        Attributes:
            nofilter_return_count (int | Unset): 1 if the company has any return order at all, else 0
     """

    nofilter_return_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        nofilter_return_count = self.nofilter_return_count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if nofilter_return_count is not UNSET:
            field_dict["nofilter_return_count"] = nofilter_return_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nofilter_return_count = d.pop("nofilter_return_count", UNSET)

        list_return_orders_response_200_meta_counts = cls(
            nofilter_return_count=nofilter_return_count,
        )


        list_return_orders_response_200_meta_counts.additional_properties = d
        return list_return_orders_response_200_meta_counts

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
