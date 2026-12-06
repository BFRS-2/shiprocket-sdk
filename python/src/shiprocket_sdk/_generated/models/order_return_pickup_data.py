from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderReturnPickupData")



@_attrs_define
class OrderReturnPickupData:
    """ 
        Attributes:
            id (int | Unset):
            name (str | Unset):
            email (str | Unset):
            address (str | Unset):
            address_2 (str | Unset):
            city (str | Unset):
            state (str | Unset):
            country (str | Unset):
            pin_code (str | Unset):
            phone (str | Unset):
            lat (None | Unset):
            long (None | Unset):
            order_id (int | Unset):
            created_at (str | Unset):
            updated_at (str | Unset):
     """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    email: str | Unset = UNSET
    address: str | Unset = UNSET
    address_2: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    pin_code: str | Unset = UNSET
    phone: str | Unset = UNSET
    lat: None | Unset = UNSET
    long: None | Unset = UNSET
    order_id: int | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        email = self.email

        address = self.address

        address_2 = self.address_2

        city = self.city

        state = self.state

        country = self.country

        pin_code = self.pin_code

        phone = self.phone

        lat = self.lat

        long = self.long

        order_id = self.order_id

        created_at = self.created_at

        updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if email is not UNSET:
            field_dict["email"] = email
        if address is not UNSET:
            field_dict["address"] = address
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if country is not UNSET:
            field_dict["country"] = country
        if pin_code is not UNSET:
            field_dict["pin_code"] = pin_code
        if phone is not UNSET:
            field_dict["phone"] = phone
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        email = d.pop("email", UNSET)

        address = d.pop("address", UNSET)

        address_2 = d.pop("address_2", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        pin_code = d.pop("pin_code", UNSET)

        phone = d.pop("phone", UNSET)

        lat = d.pop("lat", UNSET)

        long = d.pop("long", UNSET)

        order_id = d.pop("order_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        order_return_pickup_data = cls(
            id=id,
            name=name,
            email=email,
            address=address,
            address_2=address_2,
            city=city,
            state=state,
            country=country,
            pin_code=pin_code,
            phone=phone,
            lat=lat,
            long=long,
            order_id=order_id,
            created_at=created_at,
            updated_at=updated_at,
        )


        order_return_pickup_data.additional_properties = d
        return order_return_pickup_data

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
