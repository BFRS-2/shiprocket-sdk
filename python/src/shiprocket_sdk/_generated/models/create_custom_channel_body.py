from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateCustomChannelBody")



@_attrs_define
class CreateCustomChannelBody:
    """ 
        Attributes:
            name (str): Name of the channel, up to 12 characters. It must not be the name of a channel you already have.
            order_status_mapper (bool | Unset): Kept with the channel as its order-status setting; a custom channel (the
                kind this operation creates) does not push status updates, so it has no effect here.
            payment_status_mapper (bool | Unset): Send `true` to classify the orders of this channel as COD or prepaid from
                the payment names you list in `mapped_payment_statuses`.
            brand_name (str | Unset): Brand label on invoices and shipping labels. Max 50 characters. It is dropped when it
                is not written in English.
            brand_logo (str | Unset): URL of the brand logo shown for the channel.
     """

    name: str
    order_status_mapper: bool | Unset = UNSET
    payment_status_mapper: bool | Unset = UNSET
    brand_name: str | Unset = UNSET
    brand_logo: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        order_status_mapper = self.order_status_mapper

        payment_status_mapper = self.payment_status_mapper

        brand_name = self.brand_name

        brand_logo = self.brand_logo


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
        })
        if order_status_mapper is not UNSET:
            field_dict["order_status_mapper"] = order_status_mapper
        if payment_status_mapper is not UNSET:
            field_dict["payment_status_mapper"] = payment_status_mapper
        if brand_name is not UNSET:
            field_dict["brand_name"] = brand_name
        if brand_logo is not UNSET:
            field_dict["brand_logo"] = brand_logo

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        order_status_mapper = d.pop("order_status_mapper", UNSET)

        payment_status_mapper = d.pop("payment_status_mapper", UNSET)

        brand_name = d.pop("brand_name", UNSET)

        brand_logo = d.pop("brand_logo", UNSET)

        create_custom_channel_body = cls(
            name=name,
            order_status_mapper=order_status_mapper,
            payment_status_mapper=payment_status_mapper,
            brand_name=brand_name,
            brand_logo=brand_logo,
        )


        create_custom_channel_body.additional_properties = d
        return create_custom_channel_body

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
