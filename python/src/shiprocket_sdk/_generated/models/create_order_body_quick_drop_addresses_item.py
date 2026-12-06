from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateOrderBodyQuickDropAddressesItem")



@_attrs_define
class CreateOrderBodyQuickDropAddressesItem:
    """ 
        Attributes:
            address (str): Street address of this drop.
            city (str): City of this drop.
            state (str): State of this drop.
            country (str): Country of this drop.
            pincode (str): 6-digit numeric postcode.
            phone (str): 10-digit numeric phone.
            latitude (float): Latitude of this drop location.
            longitude (float): Longitude of this drop location.
            merchant_order_id (str): Your order reference for this drop; must be unique across your account.
            first_name (str | Unset): First name at the drop address. The key must be present; the value may be empty.
            last_name (str | Unset): Last name at the drop address. The key must be present; the value may be empty.
     """

    address: str
    city: str
    state: str
    country: str
    pincode: str
    phone: str
    latitude: float
    longitude: float
    merchant_order_id: str
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        address = self.address

        city = self.city

        state = self.state

        country = self.country

        pincode = self.pincode

        phone = self.phone

        latitude = self.latitude

        longitude = self.longitude

        merchant_order_id = self.merchant_order_id

        first_name = self.first_name

        last_name = self.last_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "address": address,
            "city": city,
            "state": state,
            "country": country,
            "pincode": pincode,
            "phone": phone,
            "latitude": latitude,
            "longitude": longitude,
            "merchant_order_id": merchant_order_id,
        })
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address = d.pop("address")

        city = d.pop("city")

        state = d.pop("state")

        country = d.pop("country")

        pincode = d.pop("pincode")

        phone = d.pop("phone")

        latitude = d.pop("latitude")

        longitude = d.pop("longitude")

        merchant_order_id = d.pop("merchant_order_id")

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        create_order_body_quick_drop_addresses_item = cls(
            address=address,
            city=city,
            state=state,
            country=country,
            pincode=pincode,
            phone=phone,
            latitude=latitude,
            longitude=longitude,
            merchant_order_id=merchant_order_id,
            first_name=first_name,
            last_name=last_name,
        )


        create_order_body_quick_drop_addresses_item.additional_properties = d
        return create_order_body_quick_drop_addresses_item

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
