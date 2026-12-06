from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AddPickupLocationBodyRto")



@_attrs_define
class AddPickupLocationBodyRto:
    """ The return address for this pickup location. Send `id` to reuse an address you already have, or the address fields
    below to create a new one — not both. The key `rto_details` is accepted as an alias for this object.

        Attributes:
            id (int | Unset): Id of an existing address on your account to use as the return address. It must be one of your
                active addresses. Sending `id` together with any other key in this object is rejected with 400.
            pickup_location (str | Unset): A nickname for the return address, at most 36 characters. Required unless you
                send `id`. If an address with this nickname already exists on your account it is reused: its address fields are
                left unchanged (only `rto.email` and `rto.phone` are written) and the other `rto.*` address fields are not
                required.
            email (str | Unset): Contact email for the return address. Required unless you send `id`.
            phone (str | Unset): Contact phone number for the return address: 10 digits. Required unless you send `id`.
            address (str | Unset): Address line 1 of the return address, 10 to 190 characters. Required unless you send
                `id`.
            address_2 (str | Unset): Address line 2 of the return address.
            address_type (str | Unset): Address type of the return address. Rejected (422 validation error) if the value
                matches the nickname (`pickup_location`) of any address already on your account; otherwise stored as sent.
            city (str | Unset): City of the return address. Required unless you send `id`.
            state (str | Unset): State of the return address. Required unless you send `id`.
            country (str | Unset): Country of the return address. Required unless you send `id`.
            pin_code (str | Unset): Postal code of the return address: 6 digits. Required unless you send `id`.
            name (str | Unset): Contact person at the return address. Required unless you send `id`.
            lat (float | Unset): Latitude of the return address.
            long (float | Unset): Longitude of the return address.
            alternate_phone (str | Unset): Alternate contact phone number for the return address.
            open_time (str | Unset): Opening time of the return address. Stored on the return address. Because the same
                buffer is reused, it is also stored on the new pickup address unless you send a top-level `open_time`.
            close_time (str | Unset): Closing time of the return address. Stored on the return address. Because the same
                buffer is reused, it is also stored on the new pickup address unless you send a top-level `close_time`.
     """

    id: int | Unset = UNSET
    pickup_location: str | Unset = UNSET
    email: str | Unset = UNSET
    phone: str | Unset = UNSET
    address: str | Unset = UNSET
    address_2: str | Unset = UNSET
    address_type: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    pin_code: str | Unset = UNSET
    name: str | Unset = UNSET
    lat: float | Unset = UNSET
    long: float | Unset = UNSET
    alternate_phone: str | Unset = UNSET
    open_time: str | Unset = UNSET
    close_time: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        pickup_location = self.pickup_location

        email = self.email

        phone = self.phone

        address = self.address

        address_2 = self.address_2

        address_type = self.address_type

        city = self.city

        state = self.state

        country = self.country

        pin_code = self.pin_code

        name = self.name

        lat = self.lat

        long = self.long

        alternate_phone = self.alternate_phone

        open_time = self.open_time

        close_time = self.close_time


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if address is not UNSET:
            field_dict["address"] = address
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if address_type is not UNSET:
            field_dict["address_type"] = address_type
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if country is not UNSET:
            field_dict["country"] = country
        if pin_code is not UNSET:
            field_dict["pin_code"] = pin_code
        if name is not UNSET:
            field_dict["name"] = name
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long
        if alternate_phone is not UNSET:
            field_dict["alternate_phone"] = alternate_phone
        if open_time is not UNSET:
            field_dict["open_time"] = open_time
        if close_time is not UNSET:
            field_dict["close_time"] = close_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        address = d.pop("address", UNSET)

        address_2 = d.pop("address_2", UNSET)

        address_type = d.pop("address_type", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        pin_code = d.pop("pin_code", UNSET)

        name = d.pop("name", UNSET)

        lat = d.pop("lat", UNSET)

        long = d.pop("long", UNSET)

        alternate_phone = d.pop("alternate_phone", UNSET)

        open_time = d.pop("open_time", UNSET)

        close_time = d.pop("close_time", UNSET)

        add_pickup_location_body_rto = cls(
            id=id,
            pickup_location=pickup_location,
            email=email,
            phone=phone,
            address=address,
            address_2=address_2,
            address_type=address_type,
            city=city,
            state=state,
            country=country,
            pin_code=pin_code,
            name=name,
            lat=lat,
            long=long,
            alternate_phone=alternate_phone,
            open_time=open_time,
            close_time=close_time,
        )


        add_pickup_location_body_rto.additional_properties = d
        return add_pickup_location_body_rto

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
