from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_international_orders_response_200_meta_counts import TrackInternationalOrdersResponse200MetaCounts
  from ..models.track_international_orders_response_200_meta_pagination import TrackInternationalOrdersResponse200MetaPagination





T = TypeVar("T", bound="TrackInternationalOrdersResponse200Meta")



@_attrs_define
class TrackInternationalOrdersResponse200Meta:
    """ Pagination and counts. Absent when get_count=1.

        Attributes:
            counts (TrackInternationalOrdersResponse200MetaCounts | Unset):
            pagination (TrackInternationalOrdersResponse200MetaPagination | Unset): Paging details of the result set.
            es_gateway_total (int | Unset): Total reported by the es-gateway when it served the query; null otherwise. Set
                as a top-level meta key (not nested under pagination) on every branch.
     """

    counts: TrackInternationalOrdersResponse200MetaCounts | Unset = UNSET
    pagination: TrackInternationalOrdersResponse200MetaPagination | Unset = UNSET
    es_gateway_total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_international_orders_response_200_meta_counts import TrackInternationalOrdersResponse200MetaCounts # noqa: PLC0415
        from ..models.track_international_orders_response_200_meta_pagination import TrackInternationalOrdersResponse200MetaPagination # noqa: PLC0415
        counts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.counts, Unset):
            counts = self.counts.to_dict()

        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        es_gateway_total = self.es_gateway_total


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if counts is not UNSET:
            field_dict["counts"] = counts
        if pagination is not UNSET:
            field_dict["pagination"] = pagination
        if es_gateway_total is not UNSET:
            field_dict["es_gateway_total"] = es_gateway_total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.track_international_orders_response_200_meta_counts import TrackInternationalOrdersResponse200MetaCounts # noqa: PLC0415
        from ..models.track_international_orders_response_200_meta_pagination import TrackInternationalOrdersResponse200MetaPagination # noqa: PLC0415
        d = dict(src_dict)
        _counts = d.pop("counts", UNSET)
        counts: TrackInternationalOrdersResponse200MetaCounts | Unset
        if isinstance(_counts,  Unset):
            counts = UNSET
        else:
            counts = TrackInternationalOrdersResponse200MetaCounts.from_dict(_counts)




        _pagination = d.pop("pagination", UNSET)
        pagination: TrackInternationalOrdersResponse200MetaPagination | Unset
        if isinstance(_pagination,  Unset):
            pagination = UNSET
        else:
            pagination = TrackInternationalOrdersResponse200MetaPagination.from_dict(_pagination)




        es_gateway_total = d.pop("es_gateway_total", UNSET)

        track_international_orders_response_200_meta = cls(
            counts=counts,
            pagination=pagination,
            es_gateway_total=es_gateway_total,
        )


        track_international_orders_response_200_meta.additional_properties = d
        return track_international_orders_response_200_meta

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
