from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderOthers")



@_attrs_define
class OrderOthers:
    """ 
        Attributes:
            weight (str | Unset):
            quantity (int | Unset):
            buyer_psid (None | Unset):
            dimensions (str | Unset):
            api_order_id (str | Unset):
            company_name (str | Unset):
            currency_code (str | Unset):
            package_count (str | Unset):
            shipping_city (str | Unset):
            shipping_name (str | Unset):
            shipping_email (str | Unset):
            shipping_phone (str | Unset):
            shipping_state (str | Unset):
            custom_order_id (None | Unset):
            billing_isd_code (str | Unset):
            forward_order_id (None | Unset):
            shipping_address (str | Unset):
            shipping_charges (str | Unset):
            shipping_country (str | Unset):
            shipping_pincode (str | Unset):
            shipping_address_2 (str | Unset):
     """

    weight: str | Unset = UNSET
    quantity: int | Unset = UNSET
    buyer_psid: None | Unset = UNSET
    dimensions: str | Unset = UNSET
    api_order_id: str | Unset = UNSET
    company_name: str | Unset = UNSET
    currency_code: str | Unset = UNSET
    package_count: str | Unset = UNSET
    shipping_city: str | Unset = UNSET
    shipping_name: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    shipping_phone: str | Unset = UNSET
    shipping_state: str | Unset = UNSET
    custom_order_id: None | Unset = UNSET
    billing_isd_code: str | Unset = UNSET
    forward_order_id: None | Unset = UNSET
    shipping_address: str | Unset = UNSET
    shipping_charges: str | Unset = UNSET
    shipping_country: str | Unset = UNSET
    shipping_pincode: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        weight = self.weight

        quantity = self.quantity

        buyer_psid = self.buyer_psid

        dimensions = self.dimensions

        api_order_id = self.api_order_id

        company_name = self.company_name

        currency_code = self.currency_code

        package_count = self.package_count

        shipping_city = self.shipping_city

        shipping_name = self.shipping_name

        shipping_email = self.shipping_email

        shipping_phone = self.shipping_phone

        shipping_state = self.shipping_state

        custom_order_id = self.custom_order_id

        billing_isd_code = self.billing_isd_code

        forward_order_id = self.forward_order_id

        shipping_address = self.shipping_address

        shipping_charges = self.shipping_charges

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_address_2 = self.shipping_address_2


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if weight is not UNSET:
            field_dict["weight"] = weight
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if buyer_psid is not UNSET:
            field_dict["buyer_psid"] = buyer_psid
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if api_order_id is not UNSET:
            field_dict["api_order_id"] = api_order_id
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if package_count is not UNSET:
            field_dict["package_count"] = package_count
        if shipping_city is not UNSET:
            field_dict["shipping_city"] = shipping_city
        if shipping_name is not UNSET:
            field_dict["shipping_name"] = shipping_name
        if shipping_email is not UNSET:
            field_dict["shipping_email"] = shipping_email
        if shipping_phone is not UNSET:
            field_dict["shipping_phone"] = shipping_phone
        if shipping_state is not UNSET:
            field_dict["shipping_state"] = shipping_state
        if custom_order_id is not UNSET:
            field_dict["custom_order_id"] = custom_order_id
        if billing_isd_code is not UNSET:
            field_dict["billing_isd_code"] = billing_isd_code
        if forward_order_id is not UNSET:
            field_dict["forward_order_id"] = forward_order_id
        if shipping_address is not UNSET:
            field_dict["shipping_address"] = shipping_address
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if shipping_country is not UNSET:
            field_dict["shipping_country"] = shipping_country
        if shipping_pincode is not UNSET:
            field_dict["shipping_pincode"] = shipping_pincode
        if shipping_address_2 is not UNSET:
            field_dict["shipping_address_2"] = shipping_address_2

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        weight = d.pop("weight", UNSET)

        quantity = d.pop("quantity", UNSET)

        buyer_psid = d.pop("buyer_psid", UNSET)

        dimensions = d.pop("dimensions", UNSET)

        api_order_id = d.pop("api_order_id", UNSET)

        company_name = d.pop("company_name", UNSET)

        currency_code = d.pop("currency_code", UNSET)

        package_count = d.pop("package_count", UNSET)

        shipping_city = d.pop("shipping_city", UNSET)

        shipping_name = d.pop("shipping_name", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        shipping_phone = d.pop("shipping_phone", UNSET)

        shipping_state = d.pop("shipping_state", UNSET)

        custom_order_id = d.pop("custom_order_id", UNSET)

        billing_isd_code = d.pop("billing_isd_code", UNSET)

        forward_order_id = d.pop("forward_order_id", UNSET)

        shipping_address = d.pop("shipping_address", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        shipping_country = d.pop("shipping_country", UNSET)

        shipping_pincode = d.pop("shipping_pincode", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        order_others = cls(
            weight=weight,
            quantity=quantity,
            buyer_psid=buyer_psid,
            dimensions=dimensions,
            api_order_id=api_order_id,
            company_name=company_name,
            currency_code=currency_code,
            package_count=package_count,
            shipping_city=shipping_city,
            shipping_name=shipping_name,
            shipping_email=shipping_email,
            shipping_phone=shipping_phone,
            shipping_state=shipping_state,
            custom_order_id=custom_order_id,
            billing_isd_code=billing_isd_code,
            forward_order_id=forward_order_id,
            shipping_address=shipping_address,
            shipping_charges=shipping_charges,
            shipping_country=shipping_country,
            shipping_pincode=shipping_pincode,
            shipping_address_2=shipping_address_2,
        )


        order_others.additional_properties = d
        return order_others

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
