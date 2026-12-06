from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_country_zones_response_200_status import check_list_country_zones_response_200_status
from ..models.list_country_zones_response_200_status import ListCountryZonesResponse200Status
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_country_zones_response_200_data_item import ListCountryZonesResponse200DataItem





T = TypeVar("T", bound="ListCountryZonesResponse200")



@_attrs_define
class ListCountryZonesResponse200:
    """ 
        Attributes:
            status (ListCountryZonesResponse200Status): Always 200 on success.
            data (list[ListCountryZonesResponse200DataItem]): Zones for the country, or a single placeholder item
                `{"name":"None"}` (only the `name` key) when the country has no zones.
            postcode_required (int | Unset): 1 when an address in this country needs a postcode, 0 when it does not.
     """

    status: ListCountryZonesResponse200Status
    data: list[ListCountryZonesResponse200DataItem]
    postcode_required: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_country_zones_response_200_data_item import ListCountryZonesResponse200DataItem # noqa: PLC0415
        status: int = self.status

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)



        postcode_required = self.postcode_required


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "data": data,
        })
        if postcode_required is not UNSET:
            field_dict["postcode_required"] = postcode_required

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_country_zones_response_200_data_item import ListCountryZonesResponse200DataItem # noqa: PLC0415
        d = dict(src_dict)
        status = check_list_country_zones_response_200_status(d.pop("status"))




        data = []
        _data = d.pop("data")
        for data_item_data in (_data):
            data_item = ListCountryZonesResponse200DataItem.from_dict(data_item_data)



            data.append(data_item)


        postcode_required = d.pop("postcode_required", UNSET)

        list_country_zones_response_200 = cls(
            status=status,
            data=data,
            postcode_required=postcode_required,
        )


        list_country_zones_response_200.additional_properties = d
        return list_country_zones_response_200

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
