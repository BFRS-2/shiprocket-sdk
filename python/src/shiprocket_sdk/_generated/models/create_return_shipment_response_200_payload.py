from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_return_shipment_response_200_payload_mode import check_create_return_shipment_response_200_payload_mode
from ..models.create_return_shipment_response_200_payload_mode import CreateReturnShipmentResponse200PayloadMode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_return_shipment_response_200_payload_assigned_date_time_type_0 import CreateReturnShipmentResponse200PayloadAssignedDateTimeType0





T = TypeVar("T", bound="CreateReturnShipmentResponse200Payload")



@_attrs_define
class CreateReturnShipmentResponse200Payload:
    """ Present when status=1 (success / RTO-mapped) or on parallel-request rejection.

        Attributes:
            order_created (int | Unset):
            awb_generated (int | Unset):
            pickup_generated (int | Unset):
            pickup_scheduled_date (str | Unset):
            pickup_booked_date (str | Unset):
            order_id (int | Unset): Shiprocket order id.
            shipment_id (int | Unset):
            awb_code (str | Unset):
            courier_company_id (int | Unset):
            courier_name (str | Unset):
            assigned_date_time (CreateReturnShipmentResponse200PayloadAssignedDateTimeType0 | None | str | Unset): When the
                AWB was assigned, as an object with `date`, `timezone_type` and `timezone`. Null when no AWB was assigned in
                this call. When the response describes an existing forward shipment already in RTO or cancelled state, this is
                an ISO-8601 string instead.
            applied_weight (float | Unset):
            cod (int | Unset):
            is_qc_check (int | Unset):
            channel_order_id (str | Unset): Echo of request order_id.
            routing_code (str | Unset):
            rto_routing_code (None | str | Unset): Courier routing (sort) code for the return-to-origin leg, used on some
                courier labels. Present only when an AWB was assigned in this call. Empty string or null when the courier does
                not use one; some couriers return `NA` when no code is on file.
            pickup_token_number (str | Unset):
            awb_assign_error (str | Unset):
            pickup_generation_error (str | Unset):
            label_generation_error (str | Unset):
            order_creation_errors (str | Unset):
            transporter_gstin (str | Unset):
            courier_vendor_code (str | Unset):
            vehicle_number (str | Unset):
            is_return (int | Unset): 1 when responding with the existing forward (RTO/cancelled) shipment.
            mode (CreateReturnShipmentResponse200PayloadMode | Unset): AIR or SURFACE (RTO-mapped response).
            action (str | Unset): Parallel-request rejection only: 'PARALLEL REQUEST BEING PROCESSED'.
            error_message (str | Unset): Set when the request was rejected because another request for the same order was
                still being processed ('Assignment is in progress').
     """

    order_created: int | Unset = UNSET
    awb_generated: int | Unset = UNSET
    pickup_generated: int | Unset = UNSET
    pickup_scheduled_date: str | Unset = UNSET
    pickup_booked_date: str | Unset = UNSET
    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: int | Unset = UNSET
    courier_name: str | Unset = UNSET
    assigned_date_time: CreateReturnShipmentResponse200PayloadAssignedDateTimeType0 | None | str | Unset = UNSET
    applied_weight: float | Unset = UNSET
    cod: int | Unset = UNSET
    is_qc_check: int | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    routing_code: str | Unset = UNSET
    rto_routing_code: None | str | Unset = UNSET
    pickup_token_number: str | Unset = UNSET
    awb_assign_error: str | Unset = UNSET
    pickup_generation_error: str | Unset = UNSET
    label_generation_error: str | Unset = UNSET
    order_creation_errors: str | Unset = UNSET
    transporter_gstin: str | Unset = UNSET
    courier_vendor_code: str | Unset = UNSET
    vehicle_number: str | Unset = UNSET
    is_return: int | Unset = UNSET
    mode: CreateReturnShipmentResponse200PayloadMode | Unset = UNSET
    action: str | Unset = UNSET
    error_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_return_shipment_response_200_payload_assigned_date_time_type_0 import CreateReturnShipmentResponse200PayloadAssignedDateTimeType0 # noqa: PLC0415
        order_created = self.order_created

        awb_generated = self.awb_generated

        pickup_generated = self.pickup_generated

        pickup_scheduled_date = self.pickup_scheduled_date

        pickup_booked_date = self.pickup_booked_date

        order_id = self.order_id

        shipment_id = self.shipment_id

        awb_code = self.awb_code

        courier_company_id = self.courier_company_id

        courier_name = self.courier_name

        assigned_date_time: dict[str, Any] | None | str | Unset
        if isinstance(self.assigned_date_time, Unset):
            assigned_date_time = UNSET
        elif isinstance(self.assigned_date_time, CreateReturnShipmentResponse200PayloadAssignedDateTimeType0):
            assigned_date_time = self.assigned_date_time.to_dict()
        else:
            assigned_date_time = self.assigned_date_time

        applied_weight = self.applied_weight

        cod = self.cod

        is_qc_check = self.is_qc_check

        channel_order_id = self.channel_order_id

        routing_code = self.routing_code

        rto_routing_code: None | str | Unset
        if isinstance(self.rto_routing_code, Unset):
            rto_routing_code = UNSET
        else:
            rto_routing_code = self.rto_routing_code

        pickup_token_number = self.pickup_token_number

        awb_assign_error = self.awb_assign_error

        pickup_generation_error = self.pickup_generation_error

        label_generation_error = self.label_generation_error

        order_creation_errors = self.order_creation_errors

        transporter_gstin = self.transporter_gstin

        courier_vendor_code = self.courier_vendor_code

        vehicle_number = self.vehicle_number

        is_return = self.is_return

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode


        action = self.action

        error_message = self.error_message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order_created is not UNSET:
            field_dict["order_created"] = order_created
        if awb_generated is not UNSET:
            field_dict["awb_generated"] = awb_generated
        if pickup_generated is not UNSET:
            field_dict["pickup_generated"] = pickup_generated
        if pickup_scheduled_date is not UNSET:
            field_dict["pickup_scheduled_date"] = pickup_scheduled_date
        if pickup_booked_date is not UNSET:
            field_dict["pickup_booked_date"] = pickup_booked_date
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if assigned_date_time is not UNSET:
            field_dict["assigned_date_time"] = assigned_date_time
        if applied_weight is not UNSET:
            field_dict["applied_weight"] = applied_weight
        if cod is not UNSET:
            field_dict["cod"] = cod
        if is_qc_check is not UNSET:
            field_dict["is_qc_check"] = is_qc_check
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if routing_code is not UNSET:
            field_dict["routing_code"] = routing_code
        if rto_routing_code is not UNSET:
            field_dict["rto_routing_code"] = rto_routing_code
        if pickup_token_number is not UNSET:
            field_dict["pickup_token_number"] = pickup_token_number
        if awb_assign_error is not UNSET:
            field_dict["awb_assign_error"] = awb_assign_error
        if pickup_generation_error is not UNSET:
            field_dict["pickup_generation_error"] = pickup_generation_error
        if label_generation_error is not UNSET:
            field_dict["label_generation_error"] = label_generation_error
        if order_creation_errors is not UNSET:
            field_dict["order_creation_errors"] = order_creation_errors
        if transporter_gstin is not UNSET:
            field_dict["transporter_gstin"] = transporter_gstin
        if courier_vendor_code is not UNSET:
            field_dict["courier_vendor_code"] = courier_vendor_code
        if vehicle_number is not UNSET:
            field_dict["vehicle_number"] = vehicle_number
        if is_return is not UNSET:
            field_dict["is_return"] = is_return
        if mode is not UNSET:
            field_dict["mode"] = mode
        if action is not UNSET:
            field_dict["action"] = action
        if error_message is not UNSET:
            field_dict["error_message"] = error_message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_return_shipment_response_200_payload_assigned_date_time_type_0 import CreateReturnShipmentResponse200PayloadAssignedDateTimeType0 # noqa: PLC0415
        d = dict(src_dict)
        order_created = d.pop("order_created", UNSET)

        awb_generated = d.pop("awb_generated", UNSET)

        pickup_generated = d.pop("pickup_generated", UNSET)

        pickup_scheduled_date = d.pop("pickup_scheduled_date", UNSET)

        pickup_booked_date = d.pop("pickup_booked_date", UNSET)

        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        courier_company_id = d.pop("courier_company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        def _parse_assigned_date_time(data: object) -> CreateReturnShipmentResponse200PayloadAssignedDateTimeType0 | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                assigned_date_time_type_0 = CreateReturnShipmentResponse200PayloadAssignedDateTimeType0.from_dict(data)



                return assigned_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateReturnShipmentResponse200PayloadAssignedDateTimeType0 | None | str | Unset, data)

        assigned_date_time = _parse_assigned_date_time(d.pop("assigned_date_time", UNSET))


        applied_weight = d.pop("applied_weight", UNSET)

        cod = d.pop("cod", UNSET)

        is_qc_check = d.pop("is_qc_check", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        routing_code = d.pop("routing_code", UNSET)

        def _parse_rto_routing_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rto_routing_code = _parse_rto_routing_code(d.pop("rto_routing_code", UNSET))


        pickup_token_number = d.pop("pickup_token_number", UNSET)

        awb_assign_error = d.pop("awb_assign_error", UNSET)

        pickup_generation_error = d.pop("pickup_generation_error", UNSET)

        label_generation_error = d.pop("label_generation_error", UNSET)

        order_creation_errors = d.pop("order_creation_errors", UNSET)

        transporter_gstin = d.pop("transporter_gstin", UNSET)

        courier_vendor_code = d.pop("courier_vendor_code", UNSET)

        vehicle_number = d.pop("vehicle_number", UNSET)

        is_return = d.pop("is_return", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: CreateReturnShipmentResponse200PayloadMode | Unset
        if isinstance(_mode,  Unset):
            mode = UNSET
        else:
            mode = check_create_return_shipment_response_200_payload_mode(_mode)




        action = d.pop("action", UNSET)

        error_message = d.pop("error_message", UNSET)

        create_return_shipment_response_200_payload = cls(
            order_created=order_created,
            awb_generated=awb_generated,
            pickup_generated=pickup_generated,
            pickup_scheduled_date=pickup_scheduled_date,
            pickup_booked_date=pickup_booked_date,
            order_id=order_id,
            shipment_id=shipment_id,
            awb_code=awb_code,
            courier_company_id=courier_company_id,
            courier_name=courier_name,
            assigned_date_time=assigned_date_time,
            applied_weight=applied_weight,
            cod=cod,
            is_qc_check=is_qc_check,
            channel_order_id=channel_order_id,
            routing_code=routing_code,
            rto_routing_code=rto_routing_code,
            pickup_token_number=pickup_token_number,
            awb_assign_error=awb_assign_error,
            pickup_generation_error=pickup_generation_error,
            label_generation_error=label_generation_error,
            order_creation_errors=order_creation_errors,
            transporter_gstin=transporter_gstin,
            courier_vendor_code=courier_vendor_code,
            vehicle_number=vehicle_number,
            is_return=is_return,
            mode=mode,
            action=action,
            error_message=error_message,
        )


        create_return_shipment_response_200_payload.additional_properties = d
        return create_return_shipment_response_200_payload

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
