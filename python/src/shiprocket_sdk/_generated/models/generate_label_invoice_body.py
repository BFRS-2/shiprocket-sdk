from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="GenerateLabelInvoiceBody")



@_attrs_define
class GenerateLabelInvoiceBody:
    """ 
        Attributes:
            shipment_ids (list[int]): Shipment IDs to generate the combined label + invoice for, as an array of 1 to 200 ids
                (repeated ids are counted once). Required; an empty or missing list is refused.
     """

    shipment_ids: list[int]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        shipment_ids = self.shipment_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "shipment_ids": shipment_ids,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipment_ids = cast(list[int], d.pop("shipment_ids"))


        generate_label_invoice_body = cls(
            shipment_ids=shipment_ids,
        )


        generate_label_invoice_body.additional_properties = d
        return generate_label_invoice_body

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
