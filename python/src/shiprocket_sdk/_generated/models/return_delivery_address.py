from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ReturnDeliveryAddress")



@_attrs_define
class ReturnDeliveryAddress:
    """ 
        Attributes:
            pincode (str | Unset):
            name (str | Unset): Name of the person the return is delivered back to.
            phone (str | Unset): Phone number for the return delivery address. Returned as `xxxxxxxxxx` when phone masking
                applies to your account.
            address (str | Unset): First line of the return delivery address.
            address2 (str | Unset): Second line of the return delivery address.
            city (str | Unset): City of the return delivery address.
            state (str | Unset): State of the return delivery address.
            country (str | Unset): Country of the return delivery address.
     """

    pincode: str | Unset = UNSET
    name: str | Unset = UNSET
    phone: str | Unset = UNSET
    address: str | Unset = UNSET
    address2: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        pincode = self.pincode

        name = self.name

        phone = self.phone

        address = self.address

        address2 = self.address2

        city = self.city

        state = self.state

        country = self.country


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pincode is not UNSET:
            field_dict["pincode"] = pincode
        if name is not UNSET:
            field_dict["name"] = name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if address is not UNSET:
            field_dict["address"] = address
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pincode = d.pop("pincode", UNSET)

        name = d.pop("name", UNSET)

        phone = d.pop("phone", UNSET)

        address = d.pop("address", UNSET)

        address2 = d.pop("address2", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        return_delivery_address = cls(
            pincode=pincode,
            name=name,
            phone=phone,
            address=address,
            address2=address2,
            city=city,
            state=state,
            country=country,
        )


        return_delivery_address.additional_properties = d
        return return_delivery_address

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
