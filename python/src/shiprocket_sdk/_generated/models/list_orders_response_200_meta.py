from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_orders_response_200_meta_counts import ListOrdersResponse200MetaCounts
  from ..models.list_orders_response_200_meta_pagination import ListOrdersResponse200MetaPagination
  from ..models.list_orders_response_200_meta_permissions import ListOrdersResponse200MetaPermissions





T = TypeVar("T", bound="ListOrdersResponse200Meta")



@_attrs_define
class ListOrdersResponse200Meta:
    """ 
        Attributes:
            pagination (ListOrdersResponse200MetaPagination | Unset):
            counts (ListOrdersResponse200MetaCounts | Unset):
            permissions (ListOrdersResponse200MetaPermissions | Unset):
            es_gateway_total (int | Unset): Null unless the page was served by the search gateway.
     """

    pagination: ListOrdersResponse200MetaPagination | Unset = UNSET
    counts: ListOrdersResponse200MetaCounts | Unset = UNSET
    permissions: ListOrdersResponse200MetaPermissions | Unset = UNSET
    es_gateway_total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_orders_response_200_meta_counts import ListOrdersResponse200MetaCounts # noqa: PLC0415
        from ..models.list_orders_response_200_meta_pagination import ListOrdersResponse200MetaPagination # noqa: PLC0415
        from ..models.list_orders_response_200_meta_permissions import ListOrdersResponse200MetaPermissions # noqa: PLC0415
        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        counts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.counts, Unset):
            counts = self.counts.to_dict()

        permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions.to_dict()

        es_gateway_total = self.es_gateway_total


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pagination is not UNSET:
            field_dict["pagination"] = pagination
        if counts is not UNSET:
            field_dict["counts"] = counts
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if es_gateway_total is not UNSET:
            field_dict["es_gateway_total"] = es_gateway_total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_orders_response_200_meta_counts import ListOrdersResponse200MetaCounts # noqa: PLC0415
        from ..models.list_orders_response_200_meta_pagination import ListOrdersResponse200MetaPagination # noqa: PLC0415
        from ..models.list_orders_response_200_meta_permissions import ListOrdersResponse200MetaPermissions # noqa: PLC0415
        d = dict(src_dict)
        _pagination = d.pop("pagination", UNSET)
        pagination: ListOrdersResponse200MetaPagination | Unset
        if isinstance(_pagination,  Unset):
            pagination = UNSET
        else:
            pagination = ListOrdersResponse200MetaPagination.from_dict(_pagination)




        _counts = d.pop("counts", UNSET)
        counts: ListOrdersResponse200MetaCounts | Unset
        if isinstance(_counts,  Unset):
            counts = UNSET
        else:
            counts = ListOrdersResponse200MetaCounts.from_dict(_counts)




        _permissions = d.pop("permissions", UNSET)
        permissions: ListOrdersResponse200MetaPermissions | Unset
        if isinstance(_permissions,  Unset):
            permissions = UNSET
        else:
            permissions = ListOrdersResponse200MetaPermissions.from_dict(_permissions)




        es_gateway_total = d.pop("es_gateway_total", UNSET)

        list_orders_response_200_meta = cls(
            pagination=pagination,
            counts=counts,
            permissions=permissions,
            es_gateway_total=es_gateway_total,
        )


        list_orders_response_200_meta.additional_properties = d
        return list_orders_response_200_meta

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
