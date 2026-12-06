from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_international_orders_response_200_data_item import TrackInternationalOrdersResponse200DataItem
  from ..models.track_international_orders_response_200_meta import TrackInternationalOrdersResponse200Meta





T = TypeVar("T", bound="TrackInternationalOrdersResponse200")



@_attrs_define
class TrackInternationalOrdersResponse200:
    """ 
        Attributes:
            data (list[TrackInternationalOrdersResponse200DataItem] | Unset):
            meta (TrackInternationalOrdersResponse200Meta | Unset): Pagination and counts. Absent when get_count=1.
            count (int | Unset): Only present when get_count=1.
            es_on (int | Unset): 1 when the search gateway is enabled for your account, else 0. Only present in the count
                branches; the count itself may still come from the database.
     """

    data: list[TrackInternationalOrdersResponse200DataItem] | Unset = UNSET
    meta: TrackInternationalOrdersResponse200Meta | Unset = UNSET
    count: int | Unset = UNSET
    es_on: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_international_orders_response_200_data_item import TrackInternationalOrdersResponse200DataItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_meta import TrackInternationalOrdersResponse200Meta # noqa: PLC0415
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()

        count = self.count

        es_on = self.es_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if meta is not UNSET:
            field_dict["meta"] = meta
        if count is not UNSET:
            field_dict["count"] = count
        if es_on is not UNSET:
            field_dict["es_on"] = es_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.track_international_orders_response_200_data_item import TrackInternationalOrdersResponse200DataItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_meta import TrackInternationalOrdersResponse200Meta # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[TrackInternationalOrdersResponse200DataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = TrackInternationalOrdersResponse200DataItem.from_dict(data_item_data)



                data.append(data_item)


        _meta = d.pop("meta", UNSET)
        meta: TrackInternationalOrdersResponse200Meta | Unset
        if isinstance(_meta,  Unset):
            meta = UNSET
        else:
            meta = TrackInternationalOrdersResponse200Meta.from_dict(_meta)




        count = d.pop("count", UNSET)

        es_on = d.pop("es_on", UNSET)

        track_international_orders_response_200 = cls(
            data=data,
            meta=meta,
            count=count,
            es_on=es_on,
        )


        track_international_orders_response_200.additional_properties = d
        return track_international_orders_response_200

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
