from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="VendorDetails")



@_attrs_define
class VendorDetails:
    """ Array containing further parameters. Use to assign/add a new pickup location to your account. When present, its
    email, phone, name, address, city, state, country, pin_code and pickup_location become required.

        Attributes:
            email (str): The shipper's email address. Required with vendor_details; must be a valid email.
            phone (str): The shipper's phone number. Required with vendor_details; numeric.
            name (str): The shipper's name. Required with vendor_details; letters, digits and spaces only.
            address (str): The pickup location address. Min 10 characters (max 190) and it must contain a number (house,
                flat or road number).
            city (str): The pickup location city. Required with vendor_details.
            state (str): The pickup state. Required with vendor_details.
            country (str): The pickup location country. Required with vendor_details.
            pin_code (str): The pickup pincode. Required with vendor_details; a 6-digit number.
            pickup_location (str): New pickup location name. Max: 36 characters, alphanumeric. Must be equal to the top-
                level pickup_location.
            address_2 (str | Unset): Additional address details. 3 to 190 characters.
     """

    email: str
    phone: str
    name: str
    address: str
    city: str
    state: str
    country: str
    pin_code: str
    pickup_location: str
    address_2: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        email = self.email

        phone = self.phone

        name = self.name

        address = self.address

        city = self.city

        state = self.state

        country = self.country

        pin_code = self.pin_code

        pickup_location = self.pickup_location

        address_2 = self.address_2


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "email": email,
            "phone": phone,
            "name": name,
            "address": address,
            "city": city,
            "state": state,
            "country": country,
            "pin_code": pin_code,
            "pickup_location": pickup_location,
        })
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        phone = d.pop("phone")

        name = d.pop("name")

        address = d.pop("address")

        city = d.pop("city")

        state = d.pop("state")

        country = d.pop("country")

        pin_code = d.pop("pin_code")

        pickup_location = d.pop("pickup_location")

        address_2 = d.pop("address_2", UNSET)

        vendor_details = cls(
            email=email,
            phone=phone,
            name=name,
            address=address,
            city=city,
            state=state,
            country=country,
            pin_code=pin_code,
            pickup_location=pickup_location,
            address_2=address_2,
        )


        vendor_details.additional_properties = d
        return vendor_details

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
