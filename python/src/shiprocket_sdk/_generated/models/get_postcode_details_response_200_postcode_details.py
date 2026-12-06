from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetPostcodeDetailsResponse200PostcodeDetails")



@_attrs_define
class GetPostcodeDetailsResponse200PostcodeDetails:
    """ 
        Attributes:
            postcode (str): The postcode that was looked up.
            city (str): City name from geo_locations.
            locality (list[str]): All locality names recorded for this postcode.
            state (str): State name from geo_locations.
            state_code (str): State code from geo_locations.
            longitude (str): Longitude from geo_locations.
            latitude (str): Latitude from geo_locations.
            country (None | str | Unset): Country the postcode belongs to; null when it is not recorded.
     """

    postcode: str
    city: str
    locality: list[str]
    state: str
    state_code: str
    longitude: str
    latitude: str
    country: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        postcode = self.postcode

        city = self.city

        locality = self.locality



        state = self.state

        state_code = self.state_code

        longitude = self.longitude

        latitude = self.latitude

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "postcode": postcode,
            "city": city,
            "locality": locality,
            "state": state,
            "state_code": state_code,
            "longitude": longitude,
            "latitude": latitude,
        })
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        postcode = d.pop("postcode")

        city = d.pop("city")

        locality = cast(list[str], d.pop("locality"))


        state = d.pop("state")

        state_code = d.pop("state_code")

        longitude = d.pop("longitude")

        latitude = d.pop("latitude")

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))


        get_postcode_details_response_200_postcode_details = cls(
            postcode=postcode,
            city=city,
            locality=locality,
            state=state,
            state_code=state_code,
            longitude=longitude,
            latitude=latitude,
            country=country,
        )


        get_postcode_details_response_200_postcode_details.additional_properties = d
        return get_postcode_details_response_200_postcode_details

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
