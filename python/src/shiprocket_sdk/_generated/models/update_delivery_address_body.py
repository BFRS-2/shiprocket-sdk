from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateDeliveryAddressBody")



@_attrs_define
class UpdateDeliveryAddressBody:
    """ 
        Attributes:
            order_id (int): The Shiprocket order_id specified to the order. Required; must be an order of your account.
            shipping_customer_name (str): The name of the customer. Required; letters, spaces and common punctuation only.
                For orders that are already ready to ship or in the pickup queue only the address lines can be changed.
            shipping_phone (str): Phone number of the customer. Required: for India a 10-digit mobile number starting with
                6-9, numeric for other countries.
            shipping_address (str): Primary address of the customer. Required; 3 to 190 characters (3 to 80 when the order
                is already ready to ship or in the pickup queue).
            shipping_city (str): Shipping city name. Required; max 40 characters.
            shipping_state (str): Shipping state name. Required for India (max 30 characters); for some other countries the
                state is also required.
            shipping_country (str): Shipping country name. Required; max 50 characters. A COD order cannot be moved outside
                India.
            shipping_pincode (str): Shipping address pincode. For India: required, a 6-digit number (100000 or more). For
                other countries: required and checked against that country's pincode format when one is defined.
            shipping_address_2 (str | Unset): Further address details of the customer. Max 190 characters (80 when the order
                is already ready to ship or in the pickup queue).
            shipping_email (str | Unset): Recipient email address (validated as email when supplied).
            billing_alternate_phone (str | Unset): The customer alternate phone. Not read by this operation; use
                `billing_alt_phone`.
            lat_long_only (bool | Unset): When truthy, only latitude/longitude are validated and saved on the order; no
                address fields are changed. Rejected (400) for orders already in READY TO SHIP / PICKUP QUEUE / PICKUP ERROR;
                for those send `shipping_latitude` / `shipping_longitude` instead.
            latitude (float | Unset): Latitude to store when lat_long_only is set; required and numeric in that case.
            longitude (float | Unset): Longitude to store when lat_long_only is set; required and numeric in that case.
            billing_alt_phone (str | Unset): Alternate phone number of the customer; for an Indian address it must be a
                10-digit mobile number starting with 6-9, numeric for other countries. Not accepted once the order is in READY
                TO SHIP / PICKUP QUEUE / PICKUP ERROR. `billing_alternate_phone` is not read; send `billing_alt_phone`.
            shipping_latitude (float | Unset): Optional shipping latitude; a number between -90 and 90. Also accepted for
                orders that are ready to ship.
            shipping_longitude (float | Unset): Optional shipping longitude; a number between -180 and 180.
            isd_code (str | Unset): ISD (country calling) code of the shipping phone, for example `91`. Not validated.
                Omitting it clears the shipment ISD code on an edited address, so resend it on every update.
            customer_gstin (str | Unset): Buyer's GSTIN, stored on the shipment and printed on the invoice. Not validated;
                omitting it clears the shipment GSTIN while the order keeps the old value.
            company_name (str | Unset): Buyer's company name, stored with the delivery address and printed on the label and
                invoice. Updates the order record only; the shipment address (used for the label) keeps its existing company
                name.
     """

    order_id: int
    shipping_customer_name: str
    shipping_phone: str
    shipping_address: str
    shipping_city: str
    shipping_state: str
    shipping_country: str
    shipping_pincode: str
    shipping_address_2: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    billing_alternate_phone: str | Unset = UNSET
    lat_long_only: bool | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    billing_alt_phone: str | Unset = UNSET
    shipping_latitude: float | Unset = UNSET
    shipping_longitude: float | Unset = UNSET
    isd_code: str | Unset = UNSET
    customer_gstin: str | Unset = UNSET
    company_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        shipping_customer_name = self.shipping_customer_name

        shipping_phone = self.shipping_phone

        shipping_address = self.shipping_address

        shipping_city = self.shipping_city

        shipping_state = self.shipping_state

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_address_2 = self.shipping_address_2

        shipping_email = self.shipping_email

        billing_alternate_phone = self.billing_alternate_phone

        lat_long_only = self.lat_long_only

        latitude = self.latitude

        longitude = self.longitude

        billing_alt_phone = self.billing_alt_phone

        shipping_latitude = self.shipping_latitude

        shipping_longitude = self.shipping_longitude

        isd_code = self.isd_code

        customer_gstin = self.customer_gstin

        company_name = self.company_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "shipping_customer_name": shipping_customer_name,
            "shipping_phone": shipping_phone,
            "shipping_address": shipping_address,
            "shipping_city": shipping_city,
            "shipping_state": shipping_state,
            "shipping_country": shipping_country,
            "shipping_pincode": shipping_pincode,
        })
        if shipping_address_2 is not UNSET:
            field_dict["shipping_address_2"] = shipping_address_2
        if shipping_email is not UNSET:
            field_dict["shipping_email"] = shipping_email
        if billing_alternate_phone is not UNSET:
            field_dict["billing_alternate_phone"] = billing_alternate_phone
        if lat_long_only is not UNSET:
            field_dict["lat_long_only"] = lat_long_only
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if billing_alt_phone is not UNSET:
            field_dict["billing_alt_phone"] = billing_alt_phone
        if shipping_latitude is not UNSET:
            field_dict["shipping_latitude"] = shipping_latitude
        if shipping_longitude is not UNSET:
            field_dict["shipping_longitude"] = shipping_longitude
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if customer_gstin is not UNSET:
            field_dict["customer_gstin"] = customer_gstin
        if company_name is not UNSET:
            field_dict["company_name"] = company_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("order_id")

        shipping_customer_name = d.pop("shipping_customer_name")

        shipping_phone = d.pop("shipping_phone")

        shipping_address = d.pop("shipping_address")

        shipping_city = d.pop("shipping_city")

        shipping_state = d.pop("shipping_state")

        shipping_country = d.pop("shipping_country")

        shipping_pincode = d.pop("shipping_pincode")

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        billing_alternate_phone = d.pop("billing_alternate_phone", UNSET)

        lat_long_only = d.pop("lat_long_only", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        billing_alt_phone = d.pop("billing_alt_phone", UNSET)

        shipping_latitude = d.pop("shipping_latitude", UNSET)

        shipping_longitude = d.pop("shipping_longitude", UNSET)

        isd_code = d.pop("isd_code", UNSET)

        customer_gstin = d.pop("customer_gstin", UNSET)

        company_name = d.pop("company_name", UNSET)

        update_delivery_address_body = cls(
            order_id=order_id,
            shipping_customer_name=shipping_customer_name,
            shipping_phone=shipping_phone,
            shipping_address=shipping_address,
            shipping_city=shipping_city,
            shipping_state=shipping_state,
            shipping_country=shipping_country,
            shipping_pincode=shipping_pincode,
            shipping_address_2=shipping_address_2,
            shipping_email=shipping_email,
            billing_alternate_phone=billing_alternate_phone,
            lat_long_only=lat_long_only,
            latitude=latitude,
            longitude=longitude,
            billing_alt_phone=billing_alt_phone,
            shipping_latitude=shipping_latitude,
            shipping_longitude=shipping_longitude,
            isd_code=isd_code,
            customer_gstin=customer_gstin,
            company_name=company_name,
        )


        update_delivery_address_body.additional_properties = d
        return update_delivery_address_body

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
