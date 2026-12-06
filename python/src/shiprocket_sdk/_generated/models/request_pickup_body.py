from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.request_pickup_body_ship_now_single_click import check_request_pickup_body_ship_now_single_click
from ..models.request_pickup_body_ship_now_single_click import RequestPickupBodyShipNowSingleClick
from ..models.request_pickup_body_status import check_request_pickup_body_status
from ..models.request_pickup_body_status import RequestPickupBodyStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RequestPickupBody")



@_attrs_define
class RequestPickupBody:
    """ 
        Attributes:
            shipment_id (list[int]): The shipment id of the shipment which is requested for pickup, sent as an array (for
                example [16090109]). Required. Several ids are processed in the background.
            order_id (int | Unset): Shiprocket order id. The standard pickup flow ignores it and identifies the shipment
                with `shipment_id`; it is only read for accounts that ship on their own courier account.
            channel_order_id (str | Unset): Your channel order id. Not read by this operation at present — identify the
                shipment with `shipment_id`.
            status (RequestPickupBodyStatus | Unset): Use this field to retry if the pickup request fails. Value: retry (or
                reassign after a courier reassignment). Without it, a shipment that is already in the pickup queue is refused
                with 400 'Already in Pickup Queue.'
            force (bool | Unset):
            pickup_date (list[str] | Unset): Use this field to schedule a pickup for a future date, as a one-element array
                in YYYY-MM-DD format. Today or tomorrow books the pickup immediately; a later date (within one week) schedules
                it; a past date is rejected. You can reschedule the date till that date has not passed.
            pickup_slot (str | Unset): Optional pickup time slot stored on shipper_info before dispatching to the courier.
            pickup_slot_date (str | Unset): Optional pickup slot date stored on shipper_info before dispatching to the
                courier.
            hyperlocal_order (bool | Unset): When set, bypasses the EWay bill and invalid-status guards for hyperlocal
                orders.
            ship_now_single_click (RequestPickupBodyShipNowSingleClick | Unset): When set, also generates the shipment label
                after pickup and returns label fields in the response.
     """

    shipment_id: list[int]
    order_id: int | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    status: RequestPickupBodyStatus | Unset = UNSET
    force: bool | Unset = UNSET
    pickup_date: list[str] | Unset = UNSET
    pickup_slot: str | Unset = UNSET
    pickup_slot_date: str | Unset = UNSET
    hyperlocal_order: bool | Unset = UNSET
    ship_now_single_click: RequestPickupBodyShipNowSingleClick | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id



        order_id = self.order_id

        channel_order_id = self.channel_order_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        force = self.force

        pickup_date: list[str] | Unset = UNSET
        if not isinstance(self.pickup_date, Unset):
            pickup_date = self.pickup_date



        pickup_slot = self.pickup_slot

        pickup_slot_date = self.pickup_slot_date

        hyperlocal_order = self.hyperlocal_order

        ship_now_single_click: int | Unset = UNSET
        if not isinstance(self.ship_now_single_click, Unset):
            ship_now_single_click = self.ship_now_single_click



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "shipment_id": shipment_id,
        })
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if status is not UNSET:
            field_dict["status"] = status
        if force is not UNSET:
            field_dict["force"] = force
        if pickup_date is not UNSET:
            field_dict["pickup_date"] = pickup_date
        if pickup_slot is not UNSET:
            field_dict["pickup_slot"] = pickup_slot
        if pickup_slot_date is not UNSET:
            field_dict["pickup_slot_date"] = pickup_slot_date
        if hyperlocal_order is not UNSET:
            field_dict["hyperlocal_order"] = hyperlocal_order
        if ship_now_single_click is not UNSET:
            field_dict["ship_now_single_click"] = ship_now_single_click

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipment_id = cast(list[int], d.pop("shipment_id"))


        order_id = d.pop("order_id", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        _status = d.pop("status", UNSET)
        status: RequestPickupBodyStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_request_pickup_body_status(_status)




        force = d.pop("force", UNSET)

        pickup_date = cast(list[str], d.pop("pickup_date", UNSET))


        pickup_slot = d.pop("pickup_slot", UNSET)

        pickup_slot_date = d.pop("pickup_slot_date", UNSET)

        hyperlocal_order = d.pop("hyperlocal_order", UNSET)

        _ship_now_single_click = d.pop("ship_now_single_click", UNSET)
        ship_now_single_click: RequestPickupBodyShipNowSingleClick | Unset
        if isinstance(_ship_now_single_click,  Unset):
            ship_now_single_click = UNSET
        else:
            ship_now_single_click = check_request_pickup_body_ship_now_single_click(_ship_now_single_click)




        request_pickup_body = cls(
            shipment_id=shipment_id,
            order_id=order_id,
            channel_order_id=channel_order_id,
            status=status,
            force=force,
            pickup_date=pickup_date,
            pickup_slot=pickup_slot,
            pickup_slot_date=pickup_slot_date,
            hyperlocal_order=hyperlocal_order,
            ship_now_single_click=ship_now_single_click,
        )


        request_pickup_body.additional_properties = d
        return request_pickup_body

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
