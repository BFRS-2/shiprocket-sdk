from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CancelShipmentsBody")



@_attrs_define
class CancelShipmentsBody:
    """ 
        Attributes:
            awbs (list[str]): AWB codes of the shipments to cancel. Accepts a JSON array of strings or a single comma-
                separated string; blank entries are dropped. Required unless shipment_id or channel_order_id resolve to at least
                one AWB.
            shipment_id (list[str] | Unset): Shiprocket shipment IDs on your account; resolved to their assigned AWBs.
                Accepts an array or comma-separated string. When none of the ids resolves to an AWB the 422 body lists them in
                not_found_shipment_ids; when some resolve, the ids without an AWB are silently dropped.
            channel_order_id (list[str] | Unset): Channel order IDs belonging to the caller's company; resolved to the AWBs
                of their shipments. Accepts an array or comma-separated string.
            reason (str | Unset): Optional cancellation reason; recorded with the cancellation, including for cash-
                collection shipments.
     """

    awbs: list[str]
    shipment_id: list[str] | Unset = UNSET
    channel_order_id: list[str] | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        awbs = self.awbs



        shipment_id: list[str] | Unset = UNSET
        if not isinstance(self.shipment_id, Unset):
            shipment_id = self.shipment_id



        channel_order_id: list[str] | Unset = UNSET
        if not isinstance(self.channel_order_id, Unset):
            channel_order_id = self.channel_order_id



        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "awbs": awbs,
        })
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        awbs = cast(list[str], d.pop("awbs"))


        shipment_id = cast(list[str], d.pop("shipment_id", UNSET))


        channel_order_id = cast(list[str], d.pop("channel_order_id", UNSET))


        reason = d.pop("reason", UNSET)

        cancel_shipments_body = cls(
            awbs=awbs,
            shipment_id=shipment_id,
            channel_order_id=channel_order_id,
            reason=reason,
        )


        cancel_shipments_body.additional_properties = d
        return cancel_shipments_body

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
