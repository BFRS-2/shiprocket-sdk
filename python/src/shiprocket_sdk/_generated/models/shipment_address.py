from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ShipmentAddress")



@_attrs_define
class ShipmentAddress:
    """ Shipping address.

        Attributes:
            city (str | Unset):
            state (str | Unset):
            address (str | Unset):
            country (str | Unset):
            pincode (str | Unset):
            address_2 (str | Unset):
            company_name (None | str | Unset):
            latitude (str | Unset): Latitude of the delivery address: the value sent with the order, or resolved by
                Shiprocket for hyperlocal orders. Present only when both latitude and longitude are stored; treat as optional.
            longitude (str | Unset): Longitude of the delivery address: the value sent with the order, or resolved by
                Shiprocket for hyperlocal orders. Present only when both latitude and longitude are stored; treat as optional.
     """

    city: str | Unset = UNSET
    state: str | Unset = UNSET
    address: str | Unset = UNSET
    country: str | Unset = UNSET
    pincode: str | Unset = UNSET
    address_2: str | Unset = UNSET
    company_name: None | str | Unset = UNSET
    latitude: str | Unset = UNSET
    longitude: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        city = self.city

        state = self.state

        address = self.address

        country = self.country

        pincode = self.pincode

        address_2 = self.address_2

        company_name: None | str | Unset
        if isinstance(self.company_name, Unset):
            company_name = UNSET
        else:
            company_name = self.company_name

        latitude = self.latitude

        longitude = self.longitude


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if address is not UNSET:
            field_dict["address"] = address
        if country is not UNSET:
            field_dict["country"] = country
        if pincode is not UNSET:
            field_dict["pincode"] = pincode
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        address = d.pop("address", UNSET)

        country = d.pop("country", UNSET)

        pincode = d.pop("pincode", UNSET)

        address_2 = d.pop("address_2", UNSET)

        def _parse_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_name = _parse_company_name(d.pop("company_name", UNSET))


        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        shipment_address = cls(
            city=city,
            state=state,
            address=address,
            country=country,
            pincode=pincode,
            address_2=address_2,
            company_name=company_name,
            latitude=latitude,
            longitude=longitude,
        )


        shipment_address.additional_properties = d
        return shipment_address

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
