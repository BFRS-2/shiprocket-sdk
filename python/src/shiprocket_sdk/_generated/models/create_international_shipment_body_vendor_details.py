from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateInternationalShipmentBodyVendorDetails")



@_attrs_define
class CreateInternationalShipmentBodyVendorDetails:
    """ Pickup vendor / seller address block. May be omitted, but must not be empty when present. When present,
    pickup_location is required and every listed sub-field becomes required. Only used when the pickup location does not
    already exist on your account.

        Attributes:
            email (str): Vendor email.
            phone (str): Vendor phone; digits only. Required when vendor_details is sent.
            name (str): Vendor name (letters, digits and spaces only).
            address (str): Vendor address line 1; must contain at least one digit (house/flat/road number).
            city (str): Vendor city.
            state (str): Vendor state.
            country (str): Vendor country.
            pin_code (str): Vendor pincode; a 6-digit number.
            pickup_location (str): Must equal the top-level pickup_location value (same:pickup_location).
            address_2 (str | Unset): Vendor address line 2 (optional).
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

        create_international_shipment_body_vendor_details = cls(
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


        create_international_shipment_body_vendor_details.additional_properties = d
        return create_international_shipment_body_vendor_details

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
