from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_pickup_locations_response_200_meta_pagination import ListPickupLocationsResponse200MetaPagination





T = TypeVar("T", bound="ListPickupLocationsResponse200Meta")



@_attrs_define
class ListPickupLocationsResponse200Meta:
    """ Paging counters. Returned only when you send `page`.

        Attributes:
            pagination (ListPickupLocationsResponse200MetaPagination | Unset): Where the current page sits in the full list.
     """

    pagination: ListPickupLocationsResponse200MetaPagination | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_pickup_locations_response_200_meta_pagination import ListPickupLocationsResponse200MetaPagination # noqa: PLC0415
        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_pickup_locations_response_200_meta_pagination import ListPickupLocationsResponse200MetaPagination # noqa: PLC0415
        d = dict(src_dict)
        _pagination = d.pop("pagination", UNSET)
        pagination: ListPickupLocationsResponse200MetaPagination | Unset
        if isinstance(_pagination,  Unset):
            pagination = UNSET
        else:
            pagination = ListPickupLocationsResponse200MetaPagination.from_dict(_pagination)




        list_pickup_locations_response_200_meta = cls(
            pagination=pagination,
        )


        list_pickup_locations_response_200_meta.additional_properties = d
        return list_pickup_locations_response_200_meta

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
