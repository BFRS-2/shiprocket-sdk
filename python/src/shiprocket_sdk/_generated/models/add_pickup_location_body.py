from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.add_pickup_location_body_rto import AddPickupLocationBodyRto





T = TypeVar("T", bound="AddPickupLocationBody")



@_attrs_define
class AddPickupLocationBody:
    """ 
        Attributes:
            pickup_location (str): A nickname for the address, unique on your account and at most 36 characters. You pass
                this value as `pickup_location` when you create an order. A nickname already in use — including one on an
                address you deactivated — is rejected.
            name (str): Name of the contact person at the pickup location. At least 3 characters, and it must contain at
                least one letter.
            email (str): The shipper's email address. Required; must be a valid email.
            phone (str): Contact phone number: exactly 10 digits. If you send more, only the last 10 are kept.
            address (str): Shipper's primary address. 10 to 190 characters, and it must contain a number (house, flat or
                road number). `address` and `address_2` together may not exceed 190 characters.
            city (str): City of the pickup location.
            state (str): State of the pickup location.
            country (str): Country of the pickup location. `in`, in any case, is stored as `India`.
            pin_code (str): Pickup location pincode; a 6-digit number. Required unless both lat and long are sent, in which
                case the pincode is looked up from the coordinates (the request fails with 422 when that lookup fails).
            address_2 (str | Unset): Address line 2, 3 to 190 characters. It counts towards the 190-character limit that
                `address` and `address_2` share.
            lat (float | Unset): Latitude of the pickup location. Sent together with `long` it stands in for `pin_code`.
            long (float | Unset): Longitude of the pickup location. Sent together with `lat` it stands in for `pin_code`.
            address_type (str | Unset): To be given if the address belongs to a different vendor: send 'vendor'. That turns
                on the GSTIN check and lets you send vendor_name.
            alternate_phone (str | Unset): Alternate contact phone number: 10 to 15 characters of digits and hyphens.
            company_name (str | Unset): Your company name. It is only stored when your company does not have a name yet;
                otherwise it is ignored. It does not rename an existing company.
            full_name (str | Unset): Your name. It is only stored when your user record has no first name yet; otherwise it
                is ignored.
            gstin (str | Unset): GSTIN of the vendor. Optional; when address_type is vendor and a GSTIN is sent it is
                verified, and an invalid GSTIN is rejected with 400.
            vendor_name (str | Unset): Name of the vendor, if address_type is vendor. Returned on the pickup-address list.
            is_active_pickup_address (int | Unset): Send `0` to create the address inactive. Leave it out to create an
                active address.
            open_time (str | Unset): Opening time of the pickup location. Returned on the pickup-address list.
            close_time (str | Unset): Closing time of the pickup location. Returned on the pickup-address list.
            select_days (list[str] | Unset): The working days of the pickup location. Returned on the pickup-address list.
            role (str | Unset): Role of the contact person. Returned on the pickup-address list.
            alternate_name (str | Unset): Name of the alternate contact. Stored as sent — it is not validated.
            alternate_role (str | Unset): Role of the alternate contact. Stored as sent — it is not validated.
            alternate_email (str | Unset): Email of the alternate contact. Stored as sent — it is not checked for a valid
                email address, unlike `email`.
            rto (AddPickupLocationBodyRto | Unset): The return address for this pickup location. Send `id` to reuse an
                address you already have, or the address fields below to create a new one — not both. The key `rto_details` is
                accepted as an alias for this object.
            tag (str | Unset): A tag to store on the address. Returned on the pickup-address list.
            tag_value (str | Unset): The value of that tag. Returned on the pickup-address list.
            instruction (str | Unset): A pickup instruction to store on the address. Returned on the pickup-address list.
     """

    pickup_location: str
    name: str
    email: str
    phone: str
    address: str
    city: str
    state: str
    country: str
    pin_code: str
    address_2: str | Unset = UNSET
    lat: float | Unset = UNSET
    long: float | Unset = UNSET
    address_type: str | Unset = UNSET
    alternate_phone: str | Unset = UNSET
    company_name: str | Unset = UNSET
    full_name: str | Unset = UNSET
    gstin: str | Unset = UNSET
    vendor_name: str | Unset = UNSET
    is_active_pickup_address: int | Unset = UNSET
    open_time: str | Unset = UNSET
    close_time: str | Unset = UNSET
    select_days: list[str] | Unset = UNSET
    role: str | Unset = UNSET
    alternate_name: str | Unset = UNSET
    alternate_role: str | Unset = UNSET
    alternate_email: str | Unset = UNSET
    rto: AddPickupLocationBodyRto | Unset = UNSET
    tag: str | Unset = UNSET
    tag_value: str | Unset = UNSET
    instruction: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.add_pickup_location_body_rto import AddPickupLocationBodyRto # noqa: PLC0415
        pickup_location = self.pickup_location

        name = self.name

        email = self.email

        phone = self.phone

        address = self.address

        city = self.city

        state = self.state

        country = self.country

        pin_code = self.pin_code

        address_2 = self.address_2

        lat = self.lat

        long = self.long

        address_type = self.address_type

        alternate_phone = self.alternate_phone

        company_name = self.company_name

        full_name = self.full_name

        gstin = self.gstin

        vendor_name = self.vendor_name

        is_active_pickup_address = self.is_active_pickup_address

        open_time = self.open_time

        close_time = self.close_time

        select_days: list[str] | Unset = UNSET
        if not isinstance(self.select_days, Unset):
            select_days = self.select_days



        role = self.role

        alternate_name = self.alternate_name

        alternate_role = self.alternate_role

        alternate_email = self.alternate_email

        rto: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rto, Unset):
            rto = self.rto.to_dict()

        tag = self.tag

        tag_value = self.tag_value

        instruction = self.instruction


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "pickup_location": pickup_location,
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "city": city,
            "state": state,
            "country": country,
            "pin_code": pin_code,
        })
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long
        if address_type is not UNSET:
            field_dict["address_type"] = address_type
        if alternate_phone is not UNSET:
            field_dict["alternate_phone"] = alternate_phone
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if gstin is not UNSET:
            field_dict["gstin"] = gstin
        if vendor_name is not UNSET:
            field_dict["vendor_name"] = vendor_name
        if is_active_pickup_address is not UNSET:
            field_dict["is_active_pickup_address"] = is_active_pickup_address
        if open_time is not UNSET:
            field_dict["open_time"] = open_time
        if close_time is not UNSET:
            field_dict["close_time"] = close_time
        if select_days is not UNSET:
            field_dict["select_days"] = select_days
        if role is not UNSET:
            field_dict["role"] = role
        if alternate_name is not UNSET:
            field_dict["alternate_name"] = alternate_name
        if alternate_role is not UNSET:
            field_dict["alternate_role"] = alternate_role
        if alternate_email is not UNSET:
            field_dict["alternate_email"] = alternate_email
        if rto is not UNSET:
            field_dict["rto"] = rto
        if tag is not UNSET:
            field_dict["tag"] = tag
        if tag_value is not UNSET:
            field_dict["tag_value"] = tag_value
        if instruction is not UNSET:
            field_dict["instruction"] = instruction

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_pickup_location_body_rto import AddPickupLocationBodyRto # noqa: PLC0415
        d = dict(src_dict)
        pickup_location = d.pop("pickup_location")

        name = d.pop("name")

        email = d.pop("email")

        phone = d.pop("phone")

        address = d.pop("address")

        city = d.pop("city")

        state = d.pop("state")

        country = d.pop("country")

        pin_code = d.pop("pin_code")

        address_2 = d.pop("address_2", UNSET)

        lat = d.pop("lat", UNSET)

        long = d.pop("long", UNSET)

        address_type = d.pop("address_type", UNSET)

        alternate_phone = d.pop("alternate_phone", UNSET)

        company_name = d.pop("company_name", UNSET)

        full_name = d.pop("full_name", UNSET)

        gstin = d.pop("gstin", UNSET)

        vendor_name = d.pop("vendor_name", UNSET)

        is_active_pickup_address = d.pop("is_active_pickup_address", UNSET)

        open_time = d.pop("open_time", UNSET)

        close_time = d.pop("close_time", UNSET)

        select_days = cast(list[str], d.pop("select_days", UNSET))


        role = d.pop("role", UNSET)

        alternate_name = d.pop("alternate_name", UNSET)

        alternate_role = d.pop("alternate_role", UNSET)

        alternate_email = d.pop("alternate_email", UNSET)

        _rto = d.pop("rto", UNSET)
        rto: AddPickupLocationBodyRto | Unset
        if isinstance(_rto,  Unset):
            rto = UNSET
        else:
            rto = AddPickupLocationBodyRto.from_dict(_rto)




        tag = d.pop("tag", UNSET)

        tag_value = d.pop("tag_value", UNSET)

        instruction = d.pop("instruction", UNSET)

        add_pickup_location_body = cls(
            pickup_location=pickup_location,
            name=name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            state=state,
            country=country,
            pin_code=pin_code,
            address_2=address_2,
            lat=lat,
            long=long,
            address_type=address_type,
            alternate_phone=alternate_phone,
            company_name=company_name,
            full_name=full_name,
            gstin=gstin,
            vendor_name=vendor_name,
            is_active_pickup_address=is_active_pickup_address,
            open_time=open_time,
            close_time=close_time,
            select_days=select_days,
            role=role,
            alternate_name=alternate_name,
            alternate_role=alternate_role,
            alternate_email=alternate_email,
            rto=rto,
            tag=tag,
            tag_value=tag_value,
            instruction=instruction,
        )


        add_pickup_location_body.additional_properties = d
        return add_pickup_location_body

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
