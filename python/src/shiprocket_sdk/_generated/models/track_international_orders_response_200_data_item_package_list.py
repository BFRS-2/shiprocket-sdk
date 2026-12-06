from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_international_orders_response_200_data_item_package_list_all_packages_item import TrackInternationalOrdersResponse200DataItemPackageListAllPackagesItem
  from ..models.track_international_orders_response_200_data_item_package_list_packages_item import TrackInternationalOrdersResponse200DataItemPackageListPackagesItem





T = TypeVar("T", bound="TrackInternationalOrdersResponse200DataItemPackageList")



@_attrs_define
class TrackInternationalOrdersResponse200DataItemPackageList:
    """ Package suggestions for the order.

        Attributes:
            packages (list[TrackInternationalOrdersResponse200DataItemPackageListPackagesItem] | Unset):
            selected (bool | Unset):
            select_item (bool | Unset):
            all_packages (list[TrackInternationalOrdersResponse200DataItemPackageListAllPackagesItem] | Unset):
     """

    packages: list[TrackInternationalOrdersResponse200DataItemPackageListPackagesItem] | Unset = UNSET
    selected: bool | Unset = UNSET
    select_item: bool | Unset = UNSET
    all_packages: list[TrackInternationalOrdersResponse200DataItemPackageListAllPackagesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_international_orders_response_200_data_item_package_list_all_packages_item import TrackInternationalOrdersResponse200DataItemPackageListAllPackagesItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_package_list_packages_item import TrackInternationalOrdersResponse200DataItemPackageListPackagesItem # noqa: PLC0415
        packages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.packages, Unset):
            packages = []
            for packages_item_data in self.packages:
                packages_item = packages_item_data.to_dict()
                packages.append(packages_item)



        selected = self.selected

        select_item = self.select_item

        all_packages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.all_packages, Unset):
            all_packages = []
            for all_packages_item_data in self.all_packages:
                all_packages_item = all_packages_item_data.to_dict()
                all_packages.append(all_packages_item)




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
        from ..models.track_international_orders_response_200_data_item_package_list_all_packages_item import TrackInternationalOrdersResponse200DataItemPackageListAllPackagesItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_package_list_packages_item import TrackInternationalOrdersResponse200DataItemPackageListPackagesItem # noqa: PLC0415
        d = dict(src_dict)
        _packages = d.pop("packages", UNSET)
        packages: list[TrackInternationalOrdersResponse200DataItemPackageListPackagesItem] | Unset = UNSET
        if _packages is not UNSET:
            packages = []
            for packages_item_data in _packages:
                packages_item = TrackInternationalOrdersResponse200DataItemPackageListPackagesItem.from_dict(packages_item_data)



                packages.append(packages_item)


        selected = d.pop("selected", UNSET)

        select_item = d.pop("select_item", UNSET)

        _all_packages = d.pop("all_packages", UNSET)
        all_packages: list[TrackInternationalOrdersResponse200DataItemPackageListAllPackagesItem] | Unset = UNSET
        if _all_packages is not UNSET:
            all_packages = []
            for all_packages_item_data in _all_packages:
                all_packages_item = TrackInternationalOrdersResponse200DataItemPackageListAllPackagesItem.from_dict(all_packages_item_data)



                all_packages.append(all_packages_item)


        track_international_orders_response_200_data_item_package_list = cls(
            packages=packages,
            selected=selected,
            select_item=select_item,
            all_packages=all_packages,
        )


        track_international_orders_response_200_data_item_package_list.additional_properties = d
        return track_international_orders_response_200_data_item_package_list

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
