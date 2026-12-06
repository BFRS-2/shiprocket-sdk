from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_pickup_locations_response_200_data import ListPickupLocationsResponse200Data
  from ..models.list_pickup_locations_response_200_meta import ListPickupLocationsResponse200Meta





T = TypeVar("T", bound="ListPickupLocationsResponse200")



@_attrs_define
class ListPickupLocationsResponse200:
    """ 
        Attributes:
            data (ListPickupLocationsResponse200Data | Unset): The pickup addresses and the counters that go with them.
            meta (ListPickupLocationsResponse200Meta | Unset): Paging counters. Returned only when you send `page`.
     """

    data: ListPickupLocationsResponse200Data | Unset = UNSET
    meta: ListPickupLocationsResponse200Meta | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_pickup_locations_response_200_data import ListPickupLocationsResponse200Data # noqa: PLC0415
        from ..models.list_pickup_locations_response_200_meta import ListPickupLocationsResponse200Meta # noqa: PLC0415
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_pickup_locations_response_200_data import ListPickupLocationsResponse200Data # noqa: PLC0415
        from ..models.list_pickup_locations_response_200_meta import ListPickupLocationsResponse200Meta # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: ListPickupLocationsResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = ListPickupLocationsResponse200Data.from_dict(_data)




        _meta = d.pop("meta", UNSET)
        meta: ListPickupLocationsResponse200Meta | Unset
        if isinstance(_meta,  Unset):
            meta = UNSET
        else:
            meta = ListPickupLocationsResponse200Meta.from_dict(_meta)




        list_pickup_locations_response_200 = cls(
            data=data,
            meta=meta,
        )


        list_pickup_locations_response_200.additional_properties = d
        return list_pickup_locations_response_200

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
