from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_return_orders_response_200_meta_counts import ListReturnOrdersResponse200MetaCounts
  from ..models.pagination import Pagination





T = TypeVar("T", bound="ListReturnOrdersResponse200Meta")



@_attrs_define
class ListReturnOrdersResponse200Meta:
    """ 
        Attributes:
            pagination (Pagination | Unset):
            counts (ListReturnOrdersResponse200MetaCounts | Unset):
     """

    pagination: Pagination | Unset = UNSET
    counts: ListReturnOrdersResponse200MetaCounts | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_return_orders_response_200_meta_counts import ListReturnOrdersResponse200MetaCounts # noqa: PLC0415
        from ..models.pagination import Pagination # noqa: PLC0415
        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        counts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.counts, Unset):
            counts = self.counts.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pagination is not UNSET:
            field_dict["pagination"] = pagination
        if counts is not UNSET:
            field_dict["counts"] = counts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_return_orders_response_200_meta_counts import ListReturnOrdersResponse200MetaCounts # noqa: PLC0415
        from ..models.pagination import Pagination # noqa: PLC0415
        d = dict(src_dict)
        _pagination = d.pop("pagination", UNSET)
        pagination: Pagination | Unset
        if isinstance(_pagination,  Unset):
            pagination = UNSET
        else:
            pagination = Pagination.from_dict(_pagination)




        _counts = d.pop("counts", UNSET)
        counts: ListReturnOrdersResponse200MetaCounts | Unset
        if isinstance(_counts,  Unset):
            counts = UNSET
        else:
            counts = ListReturnOrdersResponse200MetaCounts.from_dict(_counts)




        list_return_orders_response_200_meta = cls(
            pagination=pagination,
            counts=counts,
        )


        list_return_orders_response_200_meta.additional_properties = d
        return list_return_orders_response_200_meta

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
