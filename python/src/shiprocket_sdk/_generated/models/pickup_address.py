from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pickup_address_rto import PickupAddressRto





T = TypeVar("T", bound="PickupAddress")



@_attrs_define
class PickupAddress:
    """ The pickup address as it was stored.

        Attributes:
            company_id (int | Unset): Id of your company.
            pickup_code (str | Unset): The nickname you sent as `pickup_location`.
            address (str | Unset): Address line 1.
            address_2 (str | Unset): Address line 2.
            address_type (None | str | Unset): Address type, when you sent one.
            city (str | Unset): City.
            state (str | Unset): State.
            country (str | Unset): Country.
            gstin (None | str | Unset): GSTIN, when you sent one.
            pin_code (str | Unset): Postal code — the one you sent, or the one resolved from `lat` and `long`.
            phone (str | Unset): Contact phone number.
            email (str | Unset): Contact email.
            name (str | Unset): Contact person.
            alternate_phone (None | str | Unset): Alternate contact phone number.
            lat (float | None | Unset): Latitude.
            long (float | None | Unset): Longitude.
            status (int | Unset): Status of the address: active, inactive, primary, or awaiting approval.
            phone_verified (int | Unset): 1 when the contact phone number has been verified, otherwise 0.
            rto_address_id (int | Unset): Id of the linked return address. It is the address’s own id when you did not send
                an `rto` object.
            extra_info (str | Unset): The optional details you sent — vendor name, opening and closing times, working days
                and the alternate contact — as a JSON-encoded string.
            updated_at (str | Unset): When the address was last changed.
            created_at (str | Unset): When the address was created.
            id (int | Unset): Id of the pickup address — the same value as `pickup_id`.
            rto (PickupAddressRto | Unset): The return address that was created or linked. Returned only when you sent
                `rto`.
     """

    company_id: int | Unset = UNSET
    pickup_code: str | Unset = UNSET
    address: str | Unset = UNSET
    address_2: str | Unset = UNSET
    address_type: None | str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    gstin: None | str | Unset = UNSET
    pin_code: str | Unset = UNSET
    phone: str | Unset = UNSET
    email: str | Unset = UNSET
    name: str | Unset = UNSET
    alternate_phone: None | str | Unset = UNSET
    lat: float | None | Unset = UNSET
    long: float | None | Unset = UNSET
    status: int | Unset = UNSET
    phone_verified: int | Unset = UNSET
    rto_address_id: int | Unset = UNSET
    extra_info: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    created_at: str | Unset = UNSET
    id: int | Unset = UNSET
    rto: PickupAddressRto | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pickup_address_rto import PickupAddressRto # noqa: PLC0415
        company_id = self.company_id

        pickup_code = self.pickup_code

        address = self.address

        address_2 = self.address_2

        address_type: None | str | Unset
        if isinstance(self.address_type, Unset):
            address_type = UNSET
        else:
            address_type = self.address_type

        city = self.city

        state = self.state

        country = self.country

        gstin: None | str | Unset
        if isinstance(self.gstin, Unset):
            gstin = UNSET
        else:
            gstin = self.gstin

        pin_code = self.pin_code

        phone = self.phone

        email = self.email

        name = self.name

        alternate_phone: None | str | Unset
        if isinstance(self.alternate_phone, Unset):
            alternate_phone = UNSET
        else:
            alternate_phone = self.alternate_phone

        lat: float | None | Unset
        if isinstance(self.lat, Unset):
            lat = UNSET
        else:
            lat = self.lat

        long: float | None | Unset
        if isinstance(self.long, Unset):
            long = UNSET
        else:
            long = self.long

        status = self.status

        phone_verified = self.phone_verified

        rto_address_id = self.rto_address_id

        extra_info = self.extra_info

        updated_at = self.updated_at

        created_at = self.created_at

        id = self.id

        rto: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rto, Unset):
            rto = self.rto.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if company_id is not UNSET:
            field_dict["company_id"] = company_id
        if pickup_code is not UNSET:
            field_dict["pickup_code"] = pickup_code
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
        if gstin is not UNSET:
            field_dict["gstin"] = gstin
        if pin_code is not UNSET:
            field_dict["pin_code"] = pin_code
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if name is not UNSET:
            field_dict["name"] = name
        if alternate_phone is not UNSET:
            field_dict["alternate_phone"] = alternate_phone
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long
        if status is not UNSET:
            field_dict["status"] = status
        if phone_verified is not UNSET:
            field_dict["phone_verified"] = phone_verified
        if rto_address_id is not UNSET:
            field_dict["rto_address_id"] = rto_address_id
        if extra_info is not UNSET:
            field_dict["extra_info"] = extra_info
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if rto is not UNSET:
            field_dict["rto"] = rto

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pickup_address_rto import PickupAddressRto # noqa: PLC0415
        d = dict(src_dict)
        company_id = d.pop("company_id", UNSET)

        pickup_code = d.pop("pickup_code", UNSET)

        address = d.pop("address", UNSET)

        address_2 = d.pop("address_2", UNSET)

        def _parse_address_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address_type = _parse_address_type(d.pop("address_type", UNSET))


        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        def _parse_gstin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gstin = _parse_gstin(d.pop("gstin", UNSET))


        pin_code = d.pop("pin_code", UNSET)

        phone = d.pop("phone", UNSET)

        email = d.pop("email", UNSET)

        name = d.pop("name", UNSET)

        def _parse_alternate_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alternate_phone = _parse_alternate_phone(d.pop("alternate_phone", UNSET))


        def _parse_lat(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lat = _parse_lat(d.pop("lat", UNSET))


        def _parse_long(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        long = _parse_long(d.pop("long", UNSET))


        status = d.pop("status", UNSET)

        phone_verified = d.pop("phone_verified", UNSET)

        rto_address_id = d.pop("rto_address_id", UNSET)

        extra_info = d.pop("extra_info", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        created_at = d.pop("created_at", UNSET)

        id = d.pop("id", UNSET)

        _rto = d.pop("rto", UNSET)
        rto: PickupAddressRto | Unset
        if isinstance(_rto,  Unset):
            rto = UNSET
        else:
            rto = PickupAddressRto.from_dict(_rto)




        pickup_address = cls(
            company_id=company_id,
            pickup_code=pickup_code,
            address=address,
            address_2=address_2,
            address_type=address_type,
            city=city,
            state=state,
            country=country,
            gstin=gstin,
            pin_code=pin_code,
            phone=phone,
            email=email,
            name=name,
            alternate_phone=alternate_phone,
            lat=lat,
            long=long,
            status=status,
            phone_verified=phone_verified,
            rto_address_id=rto_address_id,
            extra_info=extra_info,
            updated_at=updated_at,
            created_at=created_at,
            id=id,
            rto=rto,
        )


        pickup_address.additional_properties = d
        return pickup_address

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
