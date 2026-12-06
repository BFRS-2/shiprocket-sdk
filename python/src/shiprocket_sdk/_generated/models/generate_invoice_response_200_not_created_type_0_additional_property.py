from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GenerateInvoiceResponse200NotCreatedType0AdditionalProperty")



@_attrs_define
class GenerateInvoiceResponse200NotCreatedType0AdditionalProperty:
    """ 
        Attributes:
            channel_order_id (str | Unset):
            awb (str | Unset):
            message (str | Unset):
     """

    channel_order_id: str | Unset = UNSET
    awb: str | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel_order_id = self.channel_order_id

        awb = self.awb

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if awb is not UNSET:
            field_dict["awb"] = awb
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel_order_id = d.pop("channel_order_id", UNSET)

        awb = d.pop("awb", UNSET)

        message = d.pop("message", UNSET)

        generate_invoice_response_200_not_created_type_0_additional_property = cls(
            channel_order_id=channel_order_id,
            awb=awb,
            message=message,
        )


        generate_invoice_response_200_not_created_type_0_additional_property.additional_properties = d
        return generate_invoice_response_200_not_created_type_0_additional_property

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
