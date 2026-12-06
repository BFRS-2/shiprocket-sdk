from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ReturnPickupAddress")



@_attrs_define
class ReturnPickupAddress:
    """ 
        Attributes:
            address (str | Unset):
            address_2 (str | Unset):
            city (str | Unset):
            state (str | Unset):
            pin_code (str | Unset):
            country (str | Unset):
            name (str | Unset):
            phone (str | Unset): Masked phone number
     """

    address: str | Unset = UNSET
    address_2: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    pin_code: str | Unset = UNSET
    country: str | Unset = UNSET
    name: str | Unset = UNSET
    phone: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        address = self.address

        address_2 = self.address_2

        city = self.city

        state = self.state

        pin_code = self.pin_code

        country = self.country

        name = self.name

        phone = self.phone


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if address is not UNSET:
            field_dict["address"] = address
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if pin_code is not UNSET:
            field_dict["pin_code"] = pin_code
        if country is not UNSET:
            field_dict["country"] = country
        if name is not UNSET:
            field_dict["name"] = name
        if phone is not UNSET:
            field_dict["phone"] = phone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address = d.pop("address", UNSET)

        address_2 = d.pop("address_2", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        pin_code = d.pop("pin_code", UNSET)

        country = d.pop("country", UNSET)

        name = d.pop("name", UNSET)

        phone = d.pop("phone", UNSET)

        return_pickup_address = cls(
            address=address,
            address_2=address_2,
            city=city,
            state=state,
            pin_code=pin_code,
            country=country,
            name=name,
            phone=phone,
        )


        return_pickup_address.additional_properties = d
        return return_pickup_address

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
