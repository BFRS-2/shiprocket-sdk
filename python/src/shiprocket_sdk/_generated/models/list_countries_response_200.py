from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_countries_response_200_status import check_list_countries_response_200_status
from ..models.list_countries_response_200_status import ListCountriesResponse200Status
from typing import cast

if TYPE_CHECKING:
  from ..models.list_countries_response_200_data_item import ListCountriesResponse200DataItem





T = TypeVar("T", bound="ListCountriesResponse200")



@_attrs_define
class ListCountriesResponse200:
    """ 
        Attributes:
            status (ListCountriesResponse200Status): Always 200 on success.
            data (list[ListCountriesResponse200DataItem]): Every country, each with a country_flag.
            eu_countries (list[int]):
     """

    status: ListCountriesResponse200Status
    data: list[ListCountriesResponse200DataItem]
    eu_countries: list[int]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_countries_response_200_data_item import ListCountriesResponse200DataItem # noqa: PLC0415
        status: int = self.status

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)



        eu_countries = self.eu_countries




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "data": data,
            "eu_countries": eu_countries,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_countries_response_200_data_item import ListCountriesResponse200DataItem # noqa: PLC0415
        d = dict(src_dict)
        status = check_list_countries_response_200_status(d.pop("status"))




        data = []
        _data = d.pop("data")
        for data_item_data in (_data):
            data_item = ListCountriesResponse200DataItem.from_dict(data_item_data)



            data.append(data_item)


        eu_countries = cast(list[int], d.pop("eu_countries"))


        list_countries_response_200 = cls(
            status=status,
            data=data,
            eu_countries=eu_countries,
        )


        list_countries_response_200.additional_properties = d
        return list_countries_response_200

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
