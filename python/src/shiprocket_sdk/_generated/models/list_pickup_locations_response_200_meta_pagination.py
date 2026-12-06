from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_pickup_locations_response_200_meta_pagination_links import ListPickupLocationsResponse200MetaPaginationLinks





T = TypeVar("T", bound="ListPickupLocationsResponse200MetaPagination")



@_attrs_define
class ListPickupLocationsResponse200MetaPagination:
    """ Where the current page sits in the full list.

        Attributes:
            total (int | Unset): Total number of addresses that match.
            per_page (int | Unset): Number of addresses on a page.
            current_page (int | Unset): The page you asked for.
            last_page (int | Unset): The last page number.
            links (ListPickupLocationsResponse200MetaPaginationLinks | Unset): Links to the neighbouring pages. Both links
                are built with a path that is not this endpoint; use the page numbers instead of following them.
            from_ (int | Unset): Position of the first address on this page.
            to (int | Unset): Position of the last address on this page.
     """

    total: int | Unset = UNSET
    per_page: int | Unset = UNSET
    current_page: int | Unset = UNSET
    last_page: int | Unset = UNSET
    links: ListPickupLocationsResponse200MetaPaginationLinks | Unset = UNSET
    from_: int | Unset = UNSET
    to: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_pickup_locations_response_200_meta_pagination_links import ListPickupLocationsResponse200MetaPaginationLinks # noqa: PLC0415
        total = self.total

        per_page = self.per_page

        current_page = self.current_page

        last_page = self.last_page

        links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = self.links.to_dict()

        from_ = self.from_

        to = self.to


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if per_page is not UNSET:
            field_dict["per_page"] = per_page
        if current_page is not UNSET:
            field_dict["current_page"] = current_page
        if last_page is not UNSET:
            field_dict["last_page"] = last_page
        if links is not UNSET:
            field_dict["links"] = links
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_pickup_locations_response_200_meta_pagination_links import ListPickupLocationsResponse200MetaPaginationLinks # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        per_page = d.pop("per_page", UNSET)

        current_page = d.pop("current_page", UNSET)

        last_page = d.pop("last_page", UNSET)

        _links = d.pop("links", UNSET)
        links: ListPickupLocationsResponse200MetaPaginationLinks | Unset
        if isinstance(_links,  Unset):
            links = UNSET
        else:
            links = ListPickupLocationsResponse200MetaPaginationLinks.from_dict(_links)




        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        list_pickup_locations_response_200_meta_pagination = cls(
            total=total,
            per_page=per_page,
            current_page=current_page,
            last_page=last_page,
            links=links,
            from_=from_,
            to=to,
        )


        list_pickup_locations_response_200_meta_pagination.additional_properties = d
        return list_pickup_locations_response_200_meta_pagination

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
