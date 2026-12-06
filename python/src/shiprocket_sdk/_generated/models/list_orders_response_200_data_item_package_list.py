from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_orders_response_200_data_item_package_list_select_item import ListOrdersResponse200DataItemPackageListSelectItem
  from ..models.list_orders_response_200_data_item_package_list_selected import ListOrdersResponse200DataItemPackageListSelected





T = TypeVar("T", bound="ListOrdersResponse200DataItemPackageList")



@_attrs_define
class ListOrdersResponse200DataItemPackageList:
    """ Package list built from the order's products and stored package details.

        Attributes:
            packages (list[Any] | Unset):
            selected (ListOrdersResponse200DataItemPackageListSelected | Unset):
            select_item (ListOrdersResponse200DataItemPackageListSelectItem | Unset):
            all_packages (list[Any] | Unset):
     """

    packages: list[Any] | Unset = UNSET
    selected: ListOrdersResponse200DataItemPackageListSelected | Unset = UNSET
    select_item: ListOrdersResponse200DataItemPackageListSelectItem | Unset = UNSET
    all_packages: list[Any] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_orders_response_200_data_item_package_list_select_item import ListOrdersResponse200DataItemPackageListSelectItem # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_package_list_selected import ListOrdersResponse200DataItemPackageListSelected # noqa: PLC0415
        packages: list[Any] | Unset = UNSET
        if not isinstance(self.packages, Unset):
            packages = self.packages



        selected: dict[str, Any] | Unset = UNSET
        if not isinstance(self.selected, Unset):
            selected = self.selected.to_dict()

        select_item: dict[str, Any] | Unset = UNSET
        if not isinstance(self.select_item, Unset):
            select_item = self.select_item.to_dict()

        all_packages: list[Any] | Unset = UNSET
        if not isinstance(self.all_packages, Unset):
            all_packages = self.all_packages




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if packages is not UNSET:
            field_dict["packages"] = packages
        if selected is not UNSET:
            field_dict["selected"] = selected
        if select_item is not UNSET:
            field_dict["select_item"] = select_item
        if all_packages is not UNSET:
            field_dict["all_packages"] = all_packages

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_orders_response_200_data_item_package_list_select_item import ListOrdersResponse200DataItemPackageListSelectItem # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_package_list_selected import ListOrdersResponse200DataItemPackageListSelected # noqa: PLC0415
        d = dict(src_dict)
        packages = cast(list[Any], d.pop("packages", UNSET))


        _selected = d.pop("selected", UNSET)
        selected: ListOrdersResponse200DataItemPackageListSelected | Unset
        if isinstance(_selected,  Unset):
            selected = UNSET
        else:
            selected = ListOrdersResponse200DataItemPackageListSelected.from_dict(_selected)




        _select_item = d.pop("select_item", UNSET)
        select_item: ListOrdersResponse200DataItemPackageListSelectItem | Unset
        if isinstance(_select_item,  Unset):
            select_item = UNSET
        else:
            select_item = ListOrdersResponse200DataItemPackageListSelectItem.from_dict(_select_item)




        all_packages = cast(list[Any], d.pop("all_packages", UNSET))


        list_orders_response_200_data_item_package_list = cls(
            packages=packages,
            selected=selected,
            select_item=select_item,
            all_packages=all_packages,
        )


        list_orders_response_200_data_item_package_list.additional_properties = d
        return list_orders_response_200_data_item_package_list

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
