from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ShipmentCharges")



@_attrs_define
class ShipmentCharges:
    """ Billing figures for the shipment's AWB; missing values are rendered as the literal string 'N/A'.

        Attributes:
            zone (str | Unset): Rate zone, or 'N/A'.
            cod_charges (str | Unset): COD charges, or 'N/A'.
            applied_weight_amount (str | Unset): Amount charged on applied weight, or 'N/A'.
            freight_charges (str | Unset): Applied weight amount, minus COD charges when the shipment is in an RTO status;
                '-' when no amount is recorded and 'N/A' when the amount is 0.
            applied_weight (str | Unset): Applied weight, or 'N/A'.
            charged_weight (str | Unset): Charged weight rounded to 3 decimals; empty string when null.
            charged_weight_amount (str | Unset): Amount charged on charged weight, or 'N/A'.
            charged_weight_amount_rto (str | Unset): RTO charge amount, or 'N/A'.
            applied_weight_amount_rto (str | Unset): RTO applied amount, or 'N/A'.
     """

    zone: str | Unset = UNSET
    cod_charges: str | Unset = UNSET
    applied_weight_amount: str | Unset = UNSET
    freight_charges: str | Unset = UNSET
    applied_weight: str | Unset = UNSET
    charged_weight: str | Unset = UNSET
    charged_weight_amount: str | Unset = UNSET
    charged_weight_amount_rto: str | Unset = UNSET
    applied_weight_amount_rto: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        zone = self.zone

        cod_charges = self.cod_charges

        applied_weight_amount = self.applied_weight_amount

        freight_charges = self.freight_charges

        applied_weight = self.applied_weight

        charged_weight = self.charged_weight

        charged_weight_amount = self.charged_weight_amount

        charged_weight_amount_rto = self.charged_weight_amount_rto

        applied_weight_amount_rto = self.applied_weight_amount_rto


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if zone is not UNSET:
            field_dict["zone"] = zone
        if cod_charges is not UNSET:
            field_dict["cod_charges"] = cod_charges
        if applied_weight_amount is not UNSET:
            field_dict["applied_weight_amount"] = applied_weight_amount
        if freight_charges is not UNSET:
            field_dict["freight_charges"] = freight_charges
        if applied_weight is not UNSET:
            field_dict["applied_weight"] = applied_weight
        if charged_weight is not UNSET:
            field_dict["charged_weight"] = charged_weight
        if charged_weight_amount is not UNSET:
            field_dict["charged_weight_amount"] = charged_weight_amount
        if charged_weight_amount_rto is not UNSET:
            field_dict["charged_weight_amount_rto"] = charged_weight_amount_rto
        if applied_weight_amount_rto is not UNSET:
            field_dict["applied_weight_amount_rto"] = applied_weight_amount_rto

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        zone = d.pop("zone", UNSET)

        cod_charges = d.pop("cod_charges", UNSET)

        applied_weight_amount = d.pop("applied_weight_amount", UNSET)

        freight_charges = d.pop("freight_charges", UNSET)

        applied_weight = d.pop("applied_weight", UNSET)

        charged_weight = d.pop("charged_weight", UNSET)

        charged_weight_amount = d.pop("charged_weight_amount", UNSET)

        charged_weight_amount_rto = d.pop("charged_weight_amount_rto", UNSET)

        applied_weight_amount_rto = d.pop("applied_weight_amount_rto", UNSET)

        shipment_charges = cls(
            zone=zone,
            cod_charges=cod_charges,
            applied_weight_amount=applied_weight_amount,
            freight_charges=freight_charges,
            applied_weight=applied_weight,
            charged_weight=charged_weight,
            charged_weight_amount=charged_weight_amount,
            charged_weight_amount_rto=charged_weight_amount_rto,
            applied_weight_amount_rto=applied_weight_amount_rto,
        )


        shipment_charges.additional_properties = d
        return shipment_charges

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
