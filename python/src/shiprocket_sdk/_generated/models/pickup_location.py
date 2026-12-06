from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PickupLocation")



@_attrs_define
class PickupLocation:
    """ 
        Attributes:
            id (int | Unset): Id of the pickup address. Use it as `pickup_location` id wherever an address id is asked for.
            pickup_location (str | Unset): The nickname you gave the address when you created it.
            address_type (None | str | Unset): Address type, when one was set — `vendor` for a vendor address.
            address (str | Unset): Address line 1. When an address change is pending approval this is the new line 1.
            address_2 (str | Unset): Address line 2. When an address change is pending approval this is the new line 2.
            updated_address (bool | Unset): True when an address change has been submitted and the lines above are the new
                ones.
            old_address (str | Unset): The previous address line 1 while a change is pending, otherwise an empty string.
            old_address2 (str | Unset): The previous address line 2 while a change is pending, otherwise an empty string.
            tag (str | Unset): The tag you stored on the address.
            tag_value (str | Unset): The value of that tag.
            instruction (str | Unset): The pickup instruction you stored on the address.
            city (str | Unset): City.
            state (str | Unset): State.
            country (str | Unset): Country.
            pin_code (str | Unset): Postal code.
            email (str | Unset): Contact email for the address.
            is_first_mile_pickup (int | Unset): 1 when the address is set up for first-mile pickup, otherwise 0.
            phone (str | Unset): Contact phone number.
            name (str | Unset): Contact person at the address.
            company_id (int | Unset): Id of your company.
            gstin (None | str | Unset): GSTIN recorded for the address, when there is one.
            vendor_name (None | str | Unset): Vendor name, when the address is a vendor address.
            status (int | Unset): Status of the address: active, primary, inactive, or awaiting approval.
            phone_verified (int | Unset): 1 when the contact phone number has been verified, otherwise 0.
            lat (str | Unset): Latitude of the address.
            long (str | Unset): Longitude of the address.
            open_time (None | str | Unset): Opening time you recorded for the address.
            close_time (None | str | Unset): Closing time you recorded for the address.
            warehouse_code (None | str | Unset): Warehouse code, when the address is mapped to a fulfilment warehouse.
            alternate_phone (str | Unset): Alternate contact phone number.
            rto_address_id (int | Unset): Id of the return address linked to this pickup address. It is the address’s own id
                when you did not give a separate return address.
            lat_long_status (int | Unset): 1 when latitude and longitude are both stored, otherwise 0.
            new (int | Unset): 1 when the address was created recently.
            associated_rto_address (None | Unset): The linked return address. Returned only on the paged response (when
                `page` is sent) and only when a return address is linked; otherwise null.
            is_primary_location (int | Unset): 1 when this is your primary pickup address.
            alternate_role (str | Unset): The role you recorded for the alternate contact.
            send_pickup_rto_updates (bool | Unset): Whether pickup and return updates are sent for this address.
            alternate_name (str | Unset): Alternate contact name.
            select_days (list[str] | Unset): The days you recorded as the address’s working days.
            alternate_email (str | Unset): Alternate contact email.
            role (str | Unset): The role you recorded for the contact person.
     """

    id: int | Unset = UNSET
    pickup_location: str | Unset = UNSET
    address_type: None | str | Unset = UNSET
    address: str | Unset = UNSET
    address_2: str | Unset = UNSET
    updated_address: bool | Unset = UNSET
    old_address: str | Unset = UNSET
    old_address2: str | Unset = UNSET
    tag: str | Unset = UNSET
    tag_value: str | Unset = UNSET
    instruction: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    pin_code: str | Unset = UNSET
    email: str | Unset = UNSET
    is_first_mile_pickup: int | Unset = UNSET
    phone: str | Unset = UNSET
    name: str | Unset = UNSET
    company_id: int | Unset = UNSET
    gstin: None | str | Unset = UNSET
    vendor_name: None | str | Unset = UNSET
    status: int | Unset = UNSET
    phone_verified: int | Unset = UNSET
    lat: str | Unset = UNSET
    long: str | Unset = UNSET
    open_time: None | str | Unset = UNSET
    close_time: None | str | Unset = UNSET
    warehouse_code: None | str | Unset = UNSET
    alternate_phone: str | Unset = UNSET
    rto_address_id: int | Unset = UNSET
    lat_long_status: int | Unset = UNSET
    new: int | Unset = UNSET
    associated_rto_address: None | Unset = UNSET
    is_primary_location: int | Unset = UNSET
    alternate_role: str | Unset = UNSET
    send_pickup_rto_updates: bool | Unset = UNSET
    alternate_name: str | Unset = UNSET
    select_days: list[str] | Unset = UNSET
    alternate_email: str | Unset = UNSET
    role: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        pickup_location = self.pickup_location

        address_type: None | str | Unset
        if isinstance(self.address_type, Unset):
            address_type = UNSET
        else:
            address_type = self.address_type

        address = self.address

        address_2 = self.address_2

        updated_address = self.updated_address

        old_address = self.old_address

        old_address2 = self.old_address2

        tag = self.tag

        tag_value = self.tag_value

        instruction = self.instruction

        city = self.city

        state = self.state

        country = self.country

        pin_code = self.pin_code

        email = self.email

        is_first_mile_pickup = self.is_first_mile_pickup

        phone = self.phone

        name = self.name

        company_id = self.company_id

        gstin: None | str | Unset
        if isinstance(self.gstin, Unset):
            gstin = UNSET
        else:
            gstin = self.gstin

        vendor_name: None | str | Unset
        if isinstance(self.vendor_name, Unset):
            vendor_name = UNSET
        else:
            vendor_name = self.vendor_name

        status = self.status

        phone_verified = self.phone_verified

        lat = self.lat

        long = self.long

        open_time: None | str | Unset
        if isinstance(self.open_time, Unset):
            open_time = UNSET
        else:
            open_time = self.open_time

        close_time: None | str | Unset
        if isinstance(self.close_time, Unset):
            close_time = UNSET
        else:
            close_time = self.close_time

        warehouse_code: None | str | Unset
        if isinstance(self.warehouse_code, Unset):
            warehouse_code = UNSET
        else:
            warehouse_code = self.warehouse_code

        alternate_phone = self.alternate_phone

        rto_address_id = self.rto_address_id

        lat_long_status = self.lat_long_status

        new = self.new

        associated_rto_address = self.associated_rto_address

        is_primary_location = self.is_primary_location

        alternate_role = self.alternate_role

        send_pickup_rto_updates = self.send_pickup_rto_updates

        alternate_name = self.alternate_name

        select_days: list[str] | Unset = UNSET
        if not isinstance(self.select_days, Unset):
            select_days = self.select_days



        alternate_email = self.alternate_email

        role = self.role


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if address_type is not UNSET:
            field_dict["address_type"] = address_type
        if address is not UNSET:
            field_dict["address"] = address
        if address_2 is not UNSET:
            field_dict["address_2"] = address_2
        if updated_address is not UNSET:
            field_dict["updated_address"] = updated_address
        if old_address is not UNSET:
            field_dict["old_address"] = old_address
        if old_address2 is not UNSET:
            field_dict["old_address2"] = old_address2
        if tag is not UNSET:
            field_dict["tag"] = tag
        if tag_value is not UNSET:
            field_dict["tag_value"] = tag_value
        if instruction is not UNSET:
            field_dict["instruction"] = instruction
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if country is not UNSET:
            field_dict["country"] = country
        if pin_code is not UNSET:
            field_dict["pin_code"] = pin_code
        if email is not UNSET:
            field_dict["email"] = email
        if is_first_mile_pickup is not UNSET:
            field_dict["is_first_mile_pickup"] = is_first_mile_pickup
        if phone is not UNSET:
            field_dict["phone"] = phone
        if name is not UNSET:
            field_dict["name"] = name
        if company_id is not UNSET:
            field_dict["company_id"] = company_id
        if gstin is not UNSET:
            field_dict["gstin"] = gstin
        if vendor_name is not UNSET:
            field_dict["vendor_name"] = vendor_name
        if status is not UNSET:
            field_dict["status"] = status
        if phone_verified is not UNSET:
            field_dict["phone_verified"] = phone_verified
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long
        if open_time is not UNSET:
            field_dict["open_time"] = open_time
        if close_time is not UNSET:
            field_dict["close_time"] = close_time
        if warehouse_code is not UNSET:
            field_dict["warehouse_code"] = warehouse_code
        if alternate_phone is not UNSET:
            field_dict["alternate_phone"] = alternate_phone
        if rto_address_id is not UNSET:
            field_dict["rto_address_id"] = rto_address_id
        if lat_long_status is not UNSET:
            field_dict["lat_long_status"] = lat_long_status
        if new is not UNSET:
            field_dict["new"] = new
        if associated_rto_address is not UNSET:
            field_dict["associated_rto_address"] = associated_rto_address
        if is_primary_location is not UNSET:
            field_dict["is_primary_location"] = is_primary_location
        if alternate_role is not UNSET:
            field_dict["alternate_role"] = alternate_role
        if send_pickup_rto_updates is not UNSET:
            field_dict["send_pickup_rto_updates"] = send_pickup_rto_updates
        if alternate_name is not UNSET:
            field_dict["alternate_name"] = alternate_name
        if select_days is not UNSET:
            field_dict["select_days"] = select_days
        if alternate_email is not UNSET:
            field_dict["alternate_email"] = alternate_email
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        def _parse_address_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address_type = _parse_address_type(d.pop("address_type", UNSET))


        address = d.pop("address", UNSET)

        address_2 = d.pop("address_2", UNSET)

        updated_address = d.pop("updated_address", UNSET)

        old_address = d.pop("old_address", UNSET)

        old_address2 = d.pop("old_address2", UNSET)

        tag = d.pop("tag", UNSET)

        tag_value = d.pop("tag_value", UNSET)

        instruction = d.pop("instruction", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        pin_code = d.pop("pin_code", UNSET)

        email = d.pop("email", UNSET)

        is_first_mile_pickup = d.pop("is_first_mile_pickup", UNSET)

        phone = d.pop("phone", UNSET)

        name = d.pop("name", UNSET)

        company_id = d.pop("company_id", UNSET)

        def _parse_gstin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gstin = _parse_gstin(d.pop("gstin", UNSET))


        def _parse_vendor_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vendor_name = _parse_vendor_name(d.pop("vendor_name", UNSET))


        status = d.pop("status", UNSET)

        phone_verified = d.pop("phone_verified", UNSET)

        lat = d.pop("lat", UNSET)

        long = d.pop("long", UNSET)

        def _parse_open_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        open_time = _parse_open_time(d.pop("open_time", UNSET))


        def _parse_close_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        close_time = _parse_close_time(d.pop("close_time", UNSET))


        def _parse_warehouse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warehouse_code = _parse_warehouse_code(d.pop("warehouse_code", UNSET))


        alternate_phone = d.pop("alternate_phone", UNSET)

        rto_address_id = d.pop("rto_address_id", UNSET)

        lat_long_status = d.pop("lat_long_status", UNSET)

        new = d.pop("new", UNSET)

        associated_rto_address = d.pop("associated_rto_address", UNSET)

        is_primary_location = d.pop("is_primary_location", UNSET)

        alternate_role = d.pop("alternate_role", UNSET)

        send_pickup_rto_updates = d.pop("send_pickup_rto_updates", UNSET)

        alternate_name = d.pop("alternate_name", UNSET)

        select_days = cast(list[str], d.pop("select_days", UNSET))


        alternate_email = d.pop("alternate_email", UNSET)

        role = d.pop("role", UNSET)

        pickup_location = cls(
            id=id,
            pickup_location=pickup_location,
            address_type=address_type,
            address=address,
            address_2=address_2,
            updated_address=updated_address,
            old_address=old_address,
            old_address2=old_address2,
            tag=tag,
            tag_value=tag_value,
            instruction=instruction,
            city=city,
            state=state,
            country=country,
            pin_code=pin_code,
            email=email,
            is_first_mile_pickup=is_first_mile_pickup,
            phone=phone,
            name=name,
            company_id=company_id,
            gstin=gstin,
            vendor_name=vendor_name,
            status=status,
            phone_verified=phone_verified,
            lat=lat,
            long=long,
            open_time=open_time,
            close_time=close_time,
            warehouse_code=warehouse_code,
            alternate_phone=alternate_phone,
            rto_address_id=rto_address_id,
            lat_long_status=lat_long_status,
            new=new,
            associated_rto_address=associated_rto_address,
            is_primary_location=is_primary_location,
            alternate_role=alternate_role,
            send_pickup_rto_updates=send_pickup_rto_updates,
            alternate_name=alternate_name,
            select_days=select_days,
            alternate_email=alternate_email,
            role=role,
        )


        pickup_location.additional_properties = d
        return pickup_location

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
