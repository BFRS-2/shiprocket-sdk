from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderExcData")



@_attrs_define
class OrderExcData:
    """ Trade-in (exchange offer) details for the order: exchange type, service number, price, bumped-up value, sweetener
    and requote. Always present; an empty list when the order has no trade-in.

        Attributes:
            exc_type (str | Unset):
            service_number (str | Unset):
            price (float | Unset):
            bumpedup_value (float | Unset):
            sweetner (float | Unset):
            requote_type (str | Unset):
            requotted_amount (str | Unset):
            awb (str | Unset):
            status (str | Unset):
     """

    exc_type: str | Unset = UNSET
    service_number: str | Unset = UNSET
    price: float | Unset = UNSET
    bumpedup_value: float | Unset = UNSET
    sweetner: float | Unset = UNSET
    requote_type: str | Unset = UNSET
    requotted_amount: str | Unset = UNSET
    awb: str | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        exc_type = self.exc_type

        service_number = self.service_number

        price = self.price

        bumpedup_value = self.bumpedup_value

        sweetner = self.sweetner

        requote_type = self.requote_type

        requotted_amount = self.requotted_amount

        awb = self.awb

        status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if exc_type is not UNSET:
            field_dict["exc_type"] = exc_type
        if service_number is not UNSET:
            field_dict["service_number"] = service_number
        if price is not UNSET:
            field_dict["price"] = price
        if bumpedup_value is not UNSET:
            field_dict["bumpedup_value"] = bumpedup_value
        if sweetner is not UNSET:
            field_dict["sweetner"] = sweetner
        if requote_type is not UNSET:
            field_dict["requote_type"] = requote_type
        if requotted_amount is not UNSET:
            field_dict["requotted_amount"] = requotted_amount
        if awb is not UNSET:
            field_dict["awb"] = awb
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exc_type = d.pop("exc_type", UNSET)

        service_number = d.pop("service_number", UNSET)

        price = d.pop("price", UNSET)

        bumpedup_value = d.pop("bumpedup_value", UNSET)

        sweetner = d.pop("sweetner", UNSET)

        requote_type = d.pop("requote_type", UNSET)

        requotted_amount = d.pop("requotted_amount", UNSET)

        awb = d.pop("awb", UNSET)

        status = d.pop("status", UNSET)

        order_exc_data = cls(
            exc_type=exc_type,
            service_number=service_number,
            price=price,
            bumpedup_value=bumpedup_value,
            sweetner=sweetner,
            requote_type=requote_type,
            requotted_amount=requotted_amount,
            awb=awb,
            status=status,
        )


        order_exc_data.additional_properties = d
        return order_exc_data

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
