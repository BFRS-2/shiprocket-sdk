from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AwbAssignmentShippedBy")



@_attrs_define
class AwbAssignmentShippedBy:
    """ 
        Attributes:
            shipper_company_name (str | Unset):
            shipper_address_1 (str | Unset):
            shipper_address_2 (str | Unset):
            shipper_city (str | Unset):
            shipper_state (str | Unset):
            shipper_country (str | Unset):
            shipper_postcode (str | Unset):
            shipper_first_mile_activated (int | Unset):
            shipper_phone (str | Unset):
            lat (str | Unset):
            long (str | Unset):
            shipper_email (str | Unset):
            rto_company_name (str | Unset):
            rto_address_1 (str | Unset):
            rto_address_2 (str | Unset):
            rto_city (str | Unset):
            rto_state (str | Unset):
            rto_country (str | Unset):
            rto_postcode (str | Unset):
            rto_phone (str | Unset):
            rto_email (str | Unset):
     """

    shipper_company_name: str | Unset = UNSET
    shipper_address_1: str | Unset = UNSET
    shipper_address_2: str | Unset = UNSET
    shipper_city: str | Unset = UNSET
    shipper_state: str | Unset = UNSET
    shipper_country: str | Unset = UNSET
    shipper_postcode: str | Unset = UNSET
    shipper_first_mile_activated: int | Unset = UNSET
    shipper_phone: str | Unset = UNSET
    lat: str | Unset = UNSET
    long: str | Unset = UNSET
    shipper_email: str | Unset = UNSET
    rto_company_name: str | Unset = UNSET
    rto_address_1: str | Unset = UNSET
    rto_address_2: str | Unset = UNSET
    rto_city: str | Unset = UNSET
    rto_state: str | Unset = UNSET
    rto_country: str | Unset = UNSET
    rto_postcode: str | Unset = UNSET
    rto_phone: str | Unset = UNSET
    rto_email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        shipper_company_name = self.shipper_company_name

        shipper_address_1 = self.shipper_address_1

        shipper_address_2 = self.shipper_address_2

        shipper_city = self.shipper_city

        shipper_state = self.shipper_state

        shipper_country = self.shipper_country

        shipper_postcode = self.shipper_postcode

        shipper_first_mile_activated = self.shipper_first_mile_activated

        shipper_phone = self.shipper_phone

        lat = self.lat

        long = self.long

        shipper_email = self.shipper_email

        rto_company_name = self.rto_company_name

        rto_address_1 = self.rto_address_1

        rto_address_2 = self.rto_address_2

        rto_city = self.rto_city

        rto_state = self.rto_state

        rto_country = self.rto_country

        rto_postcode = self.rto_postcode

        rto_phone = self.rto_phone

        rto_email = self.rto_email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if shipper_company_name is not UNSET:
            field_dict["shipper_company_name"] = shipper_company_name
        if shipper_address_1 is not UNSET:
            field_dict["shipper_address_1"] = shipper_address_1
        if shipper_address_2 is not UNSET:
            field_dict["shipper_address_2"] = shipper_address_2
        if shipper_city is not UNSET:
            field_dict["shipper_city"] = shipper_city
        if shipper_state is not UNSET:
            field_dict["shipper_state"] = shipper_state
        if shipper_country is not UNSET:
            field_dict["shipper_country"] = shipper_country
        if shipper_postcode is not UNSET:
            field_dict["shipper_postcode"] = shipper_postcode
        if shipper_first_mile_activated is not UNSET:
            field_dict["shipper_first_mile_activated"] = shipper_first_mile_activated
        if shipper_phone is not UNSET:
            field_dict["shipper_phone"] = shipper_phone
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long
        if shipper_email is not UNSET:
            field_dict["shipper_email"] = shipper_email
        if rto_company_name is not UNSET:
            field_dict["rto_company_name"] = rto_company_name
        if rto_address_1 is not UNSET:
            field_dict["rto_address_1"] = rto_address_1
        if rto_address_2 is not UNSET:
            field_dict["rto_address_2"] = rto_address_2
        if rto_city is not UNSET:
            field_dict["rto_city"] = rto_city
        if rto_state is not UNSET:
            field_dict["rto_state"] = rto_state
        if rto_country is not UNSET:
            field_dict["rto_country"] = rto_country
        if rto_postcode is not UNSET:
            field_dict["rto_postcode"] = rto_postcode
        if rto_phone is not UNSET:
            field_dict["rto_phone"] = rto_phone
        if rto_email is not UNSET:
            field_dict["rto_email"] = rto_email

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipper_company_name = d.pop("shipper_company_name", UNSET)

        shipper_address_1 = d.pop("shipper_address_1", UNSET)

        shipper_address_2 = d.pop("shipper_address_2", UNSET)

        shipper_city = d.pop("shipper_city", UNSET)

        shipper_state = d.pop("shipper_state", UNSET)

        shipper_country = d.pop("shipper_country", UNSET)

        shipper_postcode = d.pop("shipper_postcode", UNSET)

        shipper_first_mile_activated = d.pop("shipper_first_mile_activated", UNSET)

        shipper_phone = d.pop("shipper_phone", UNSET)

        lat = d.pop("lat", UNSET)

        long = d.pop("long", UNSET)

        shipper_email = d.pop("shipper_email", UNSET)

        rto_company_name = d.pop("rto_company_name", UNSET)

        rto_address_1 = d.pop("rto_address_1", UNSET)

        rto_address_2 = d.pop("rto_address_2", UNSET)

        rto_city = d.pop("rto_city", UNSET)

        rto_state = d.pop("rto_state", UNSET)

        rto_country = d.pop("rto_country", UNSET)

        rto_postcode = d.pop("rto_postcode", UNSET)

        rto_phone = d.pop("rto_phone", UNSET)

        rto_email = d.pop("rto_email", UNSET)

        awb_assignment_shipped_by = cls(
            shipper_company_name=shipper_company_name,
            shipper_address_1=shipper_address_1,
            shipper_address_2=shipper_address_2,
            shipper_city=shipper_city,
            shipper_state=shipper_state,
            shipper_country=shipper_country,
            shipper_postcode=shipper_postcode,
            shipper_first_mile_activated=shipper_first_mile_activated,
            shipper_phone=shipper_phone,
            lat=lat,
            long=long,
            shipper_email=shipper_email,
            rto_company_name=rto_company_name,
            rto_address_1=rto_address_1,
            rto_address_2=rto_address_2,
            rto_city=rto_city,
            rto_state=rto_state,
            rto_country=rto_country,
            rto_postcode=rto_postcode,
            rto_phone=rto_phone,
            rto_email=rto_email,
        )


        awb_assignment_shipped_by.additional_properties = d
        return awb_assignment_shipped_by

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
