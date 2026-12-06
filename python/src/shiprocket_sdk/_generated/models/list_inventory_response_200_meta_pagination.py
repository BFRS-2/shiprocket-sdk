from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_inventory_response_200_meta_pagination_links import ListInventoryResponse200MetaPaginationLinks





T = TypeVar("T", bound="ListInventoryResponse200MetaPagination")



@_attrs_define
class ListInventoryResponse200MetaPagination:
    """ 
        Attributes:
            total (int | Unset): Fixed 9999999 on the custom sort_by+sort path
            count (int | None | Unset):
            per_page (int | None | Unset):
            current_page (int | Unset):
            total_pages (int | None | Unset):
            links (ListInventoryResponse200MetaPaginationLinks | Unset):
     """

    total: int | Unset = UNSET
    count: int | None | Unset = UNSET
    per_page: int | None | Unset = UNSET
    current_page: int | Unset = UNSET
    total_pages: int | None | Unset = UNSET
    links: ListInventoryResponse200MetaPaginationLinks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_inventory_response_200_meta_pagination_links import ListInventoryResponse200MetaPaginationLinks # noqa: PLC0415
        total = self.total

        count: int | None | Unset
        if isinstance(self.count, Unset):
            count = UNSET
        else:
            count = self.count

        per_page: int | None | Unset
        if isinstance(self.per_page, Unset):
            per_page = UNSET
        else:
            per_page = self.per_page

        current_page = self.current_page

        total_pages: int | None | Unset
        if isinstance(self.total_pages, Unset):
            total_pages = UNSET
        else:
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
        from ..models.list_inventory_response_200_meta_pagination_links import ListInventoryResponse200MetaPaginationLinks # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        def _parse_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        count = _parse_count(d.pop("count", UNSET))


        def _parse_per_page(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        per_page = _parse_per_page(d.pop("per_page", UNSET))


        current_page = d.pop("current_page", UNSET)

        def _parse_total_pages(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_pages = _parse_total_pages(d.pop("total_pages", UNSET))


        _links = d.pop("links", UNSET)
        links: ListInventoryResponse200MetaPaginationLinks | Unset
        if isinstance(_links,  Unset):
            links = UNSET
        else:
            links = ListInventoryResponse200MetaPaginationLinks.from_dict(_links)




        list_inventory_response_200_meta_pagination = cls(
            total=total,
            count=count,
            per_page=per_page,
            current_page=current_page,
            total_pages=total_pages,
            links=links,
        )


        list_inventory_response_200_meta_pagination.additional_properties = d
        return list_inventory_response_200_meta_pagination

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
