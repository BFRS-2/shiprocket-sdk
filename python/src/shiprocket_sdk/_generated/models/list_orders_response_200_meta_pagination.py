from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_orders_response_200_meta_pagination_links import ListOrdersResponse200MetaPaginationLinks





T = TypeVar("T", bound="ListOrdersResponse200MetaPagination")



@_attrs_define
class ListOrdersResponse200MetaPagination:
    """ 
        Attributes:
            total (int | Unset): Total matching orders.
            count (int | Unset): Items in this page.
            per_page (int | Unset): Page size used by the listing.
            current_page (int | Unset): 1-based current page number.
            total_pages (int | Unset): Total page count.
            links (ListOrdersResponse200MetaPaginationLinks | Unset): Optional pagination links emitted by the paginator.
     """

    total: int | Unset = UNSET
    count: int | Unset = UNSET
    per_page: int | Unset = UNSET
    current_page: int | Unset = UNSET
    total_pages: int | Unset = UNSET
    links: ListOrdersResponse200MetaPaginationLinks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_orders_response_200_meta_pagination_links import ListOrdersResponse200MetaPaginationLinks # noqa: PLC0415
        total = self.total

        count = self.count

        per_page = self.per_page

        current_page = self.current_page

        total_pages = self.total_pages

        links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = self.links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if count is not UNSET:
            field_dict["count"] = count
        if per_page is not UNSET:
            field_dict["per_page"] = per_page
        if current_page is not UNSET:
            field_dict["current_page"] = current_page
        if total_pages is not UNSET:
            field_dict["total_pages"] = total_pages
        if links is not UNSET:
            field_dict["links"] = links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_orders_response_200_meta_pagination_links import ListOrdersResponse200MetaPaginationLinks # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        count = d.pop("count", UNSET)

        per_page = d.pop("per_page", UNSET)

        current_page = d.pop("current_page", UNSET)

        total_pages = d.pop("total_pages", UNSET)

        _links = d.pop("links", UNSET)
        links: ListOrdersResponse200MetaPaginationLinks | Unset
        if isinstance(_links,  Unset):
            links = UNSET
        else:
            links = ListOrdersResponse200MetaPaginationLinks.from_dict(_links)




        list_orders_response_200_meta_pagination = cls(
            total=total,
            count=count,
            per_page=per_page,
            current_page=current_page,
            total_pages=total_pages,
            links=links,
        )


        list_orders_response_200_meta_pagination.additional_properties = d
        return list_orders_response_200_meta_pagination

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
