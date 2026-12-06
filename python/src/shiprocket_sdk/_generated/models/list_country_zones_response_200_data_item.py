from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListCountryZonesResponse200DataItem")



@_attrs_define
class ListCountryZonesResponse200DataItem:
    """ 
        Attributes:
            name (str): Zone (state/province) name, or the literal "None" placeholder.
            id (int | Unset): Zone primary key. Absent in the "None" placeholder.
            country_id (int | Unset): Owning country id. Absent in the "None" placeholder.
            code (str | Unset): Zone code (string, up to 32 chars). Absent in the "None" placeholder.
            state_code (None | str | Unset): State code of the state.
            status (int | Unset): Zone status flag (tinyint). Not filtered by the query; absent in the "None" placeholder.
     """

    name: str
    id: int | Unset = UNSET
    country_id: int | Unset = UNSET
    code: str | Unset = UNSET
    state_code: None | str | Unset = UNSET
    status: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        id = self.id

        country_id = self.country_id

        code = self.code

        state_code: None | str | Unset
        if isinstance(self.state_code, Unset):
            state_code = UNSET
        else:
            state_code = self.state_code

        status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
        })
        if id is not UNSET:
            field_dict["id"] = id
        if country_id is not UNSET:
            field_dict["country_id"] = country_id
        if code is not UNSET:
            field_dict["code"] = code
        if state_code is not UNSET:
            field_dict["state_code"] = state_code
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        id = d.pop("id", UNSET)

        country_id = d.pop("country_id", UNSET)

        code = d.pop("code", UNSET)

        def _parse_state_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state_code = _parse_state_code(d.pop("state_code", UNSET))


        status = d.pop("status", UNSET)

        list_country_zones_response_200_data_item = cls(
            name=name,
            id=id,
            country_id=country_id,
            code=code,
            state_code=state_code,
            status=status,
        )


        list_country_zones_response_200_data_item.additional_properties = d
        return list_country_zones_response_200_data_item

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
