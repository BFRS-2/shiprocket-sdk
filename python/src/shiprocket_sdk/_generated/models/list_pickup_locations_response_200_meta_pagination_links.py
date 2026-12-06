from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListPickupLocationsResponse200MetaPaginationLinks")



@_attrs_define
class ListPickupLocationsResponse200MetaPaginationLinks:
    """ Links to the neighbouring pages. Both links are built with a path that is not this endpoint; use the page numbers
    instead of following them.

        Attributes:
            previous (str | Unset): Link to the previous page. It is built from the next page’s link, so do not rely on it
                for paging backwards. Built from the *next* page URL and prefixed with a path that is not this endpoint; do not
                use it for paging backwards.
            next_ (str | Unset): Link to the next page. Built with a path that is not this endpoint; use `current_page + 1`
                instead.
     """

    previous: str | Unset = UNSET
    next_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        previous = self.previous

        next_ = self.next_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if previous is not UNSET:
            field_dict["previous"] = previous
        if next_ is not UNSET:
            field_dict["next"] = next_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        previous = d.pop("previous", UNSET)

        next_ = d.pop("next", UNSET)

        list_pickup_locations_response_200_meta_pagination_links = cls(
            previous=previous,
            next_=next_,
        )


        list_pickup_locations_response_200_meta_pagination_links.additional_properties = d
        return list_pickup_locations_response_200_meta_pagination_links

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
