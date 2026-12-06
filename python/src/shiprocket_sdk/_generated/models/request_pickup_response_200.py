from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.request_pickup_response_200_smart_reassignment_status import check_request_pickup_response_200_smart_reassignment_status
from ..models.request_pickup_response_200_smart_reassignment_status import RequestPickupResponse200SmartReassignmentStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.request_pickup_response_200_response import RequestPickupResponse200Response





T = TypeVar("T", bound="RequestPickupResponse200")



@_attrs_define
class RequestPickupResponse200:
    """ 
        Attributes:
            pickup_status (int | Unset): 1 = pickup booked/queued successfully; 0 = failure. Present on the immediate-pickup
                path.
            response (RequestPickupResponse200Response | Unset): Courier-specific response payload.
            smart_reassignment_status (RequestPickupResponse200SmartReassignmentStatus | Unset): Present only on the smart-
                assign pickup path. 0 for API requests; 1 only when the pickup followed an internal courier re-assignment.
            Status (bool | Unset): Future-pickup-schedule result flag.
            Message (str | Unset): Future-pickup-schedule result message.
            status (int | Unset):
            message (str | Unset): 'Bulk Pickup Schedule in progress'.
            label_created (str | Unset): Returned on the ship_now_single_click path: indicator of whether the label was
                created.
            label_url (str | Unset): Returned on the ship_now_single_click path: URL of the generated shipment label.
            ship_now_single_click (int | Unset): Echo of the request's ship_now_single_click flag.
            pusher_id (int | Unset):
            total_awbs (int | Unset): Number of shipments queued for pickup.
            booked_date (str | Unset): Future pickup only: the date the pickup was scheduled for.
            status_code (int | Unset): Present on error responses relayed from the pickup service.
     """

    pickup_status: int | Unset = UNSET
    response: RequestPickupResponse200Response | Unset = UNSET
    smart_reassignment_status: RequestPickupResponse200SmartReassignmentStatus | Unset = UNSET
    Status: bool | Unset = UNSET
    Message: str | Unset = UNSET
    status: int | Unset = UNSET
    message: str | Unset = UNSET
    label_created: str | Unset = UNSET
    label_url: str | Unset = UNSET
    ship_now_single_click: int | Unset = UNSET
    pusher_id: int | Unset = UNSET
    total_awbs: int | Unset = UNSET
    booked_date: str | Unset = UNSET
    status_code: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.request_pickup_response_200_response import RequestPickupResponse200Response # noqa: PLC0415
        pickup_status = self.pickup_status

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        smart_reassignment_status: int | Unset = UNSET
        if not isinstance(self.smart_reassignment_status, Unset):
            smart_reassignment_status = self.smart_reassignment_status


        Status = self.Status

        Message = self.Message

        status = self.status

        message = self.message

        label_created = self.label_created

        label_url = self.label_url

        ship_now_single_click = self.ship_now_single_click

        pusher_id = self.pusher_id

        total_awbs = self.total_awbs

        booked_date = self.booked_date

        status_code = self.status_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pickup_status is not UNSET:
            field_dict["pickup_status"] = pickup_status
        if response is not UNSET:
            field_dict["response"] = response
        if smart_reassignment_status is not UNSET:
            field_dict["smart_reassignment_status"] = smart_reassignment_status
        if Status is not UNSET:
            field_dict["Status"] = Status
        if Message is not UNSET:
            field_dict["Message"] = Message
        if status is not UNSET:
            field_dict["status"] = status
        if message is not UNSET:
            field_dict["message"] = message
        if label_created is not UNSET:
            field_dict["label_created"] = label_created
        if label_url is not UNSET:
            field_dict["label_url"] = label_url
        if ship_now_single_click is not UNSET:
            field_dict["ship_now_single_click"] = ship_now_single_click
        if pusher_id is not UNSET:
            field_dict["pusher_id"] = pusher_id
        if total_awbs is not UNSET:
            field_dict["total_awbs"] = total_awbs
        if booked_date is not UNSET:
            field_dict["Booked_date"] = booked_date
        if status_code is not UNSET:
            field_dict["status_code"] = status_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.request_pickup_response_200_response import RequestPickupResponse200Response # noqa: PLC0415
        d = dict(src_dict)
        pickup_status = d.pop("pickup_status", UNSET)

        _response = d.pop("response", UNSET)
        response: RequestPickupResponse200Response | Unset
        if isinstance(_response,  Unset):
            response = UNSET
        else:
            response = RequestPickupResponse200Response.from_dict(_response)




        _smart_reassignment_status = d.pop("smart_reassignment_status", UNSET)
        smart_reassignment_status: RequestPickupResponse200SmartReassignmentStatus | Unset
        if isinstance(_smart_reassignment_status,  Unset):
            smart_reassignment_status = UNSET
        else:
            smart_reassignment_status = check_request_pickup_response_200_smart_reassignment_status(_smart_reassignment_status)




        Status = d.pop("Status", UNSET)

        Message = d.pop("Message", UNSET)

        status = d.pop("status", UNSET)

        message = d.pop("message", UNSET)

        label_created = d.pop("label_created", UNSET)

        label_url = d.pop("label_url", UNSET)

        ship_now_single_click = d.pop("ship_now_single_click", UNSET)

        pusher_id = d.pop("pusher_id", UNSET)

        total_awbs = d.pop("total_awbs", UNSET)

        booked_date = d.pop("Booked_date", UNSET)

        status_code = d.pop("status_code", UNSET)

        request_pickup_response_200 = cls(
            pickup_status=pickup_status,
            response=response,
            smart_reassignment_status=smart_reassignment_status,
            Status=Status,
            Message=Message,
            status=status,
            message=message,
            label_created=label_created,
            label_url=label_url,
            ship_now_single_click=ship_now_single_click,
            pusher_id=pusher_id,
            total_awbs=total_awbs,
            booked_date=booked_date,
            status_code=status_code,
        )


        request_pickup_response_200.additional_properties = d
        return request_pickup_response_200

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
