from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_international_shipment_response_200_payload_order_creation_errors import CreateInternationalShipmentResponse200PayloadOrderCreationErrors





T = TypeVar("T", bound="CreateInternationalShipmentResponse200Payload")



@_attrs_define
class CreateInternationalShipmentResponse200Payload:
    """ status=1: the accumulated per-step response data (the base keys, always present, plus any optional per-step keys
    below). status=0: only action, error_message, awb_code, courier_company_id, courier_name, assigned_date_time,
    routing_code and shipment_id.

        Attributes:
            pickup_location_added (int | Unset): Success payload: 1 when the pickup location was created by this call, else
                0.
            pickup_location_id (int | Unset): Success payload, optional: id of the pickup location created by this call.
            pickup_location_error (str | Unset): Success payload, optional: message returned by the add-pickup-location
                step.
            order_created (int | Unset): Success payload: 1 when the ad-hoc order was created (or an existing order was
                reused), else 0.
            order_created_message (str | Unset): Success payload, optional: message from the order-creation step.
            order_creation_errors (CreateInternationalShipmentResponse200PayloadOrderCreationErrors | Unset): Success
                payload, optional: per-field errors returned by the ad-hoc order-creation endpoint.
            awb_generated (int | Unset): Success payload: 1 when an AWB was assigned, else 0.
            awb_assign_error (str | Unset): Success payload, optional: reason AWB assignment did not succeed (e.g. 'Given
                courier_id is not serviceable!!').
            label_generated (int | Unset): Success payload: 1 when the shipping label was generated, else 0.
            label_generation_error (str | Unset): Success payload, optional: label-generation failure message.
            pickup_generated (int | Unset): Success payload: 1 when pickup was scheduled (or already generated/queued on an
                idempotent retry), else 0.
            pickup_generation_error (str | Unset): Success payload, optional: pickup failure message; the literal value
                'Pickup queued' still allows manifest generation to proceed.
            pickup_token_number (str | Unset): Success payload, optional: courier pickup token number.
            manifest_generated (int | Unset): Success payload: 1 when the manifest was generated, else 0.
            manifest_generation_error (str | Unset): Success payload, optional: manifest failure message.
            pickup_scheduled_date (str | Unset): Success payload: date the pickup was scheduled for (null when not
                scheduled).
            pickup_booked_date (str | Unset): Success payload: pickup booking date returned on the Status/Booked_date branch
                (null otherwise).
            order_id (int | Unset): Success payload: Shiprocket order id (null when no order was created).
            shipment_id (int | Unset): Shiprocket shipment id. Present in both the success payload and the failure payload
                (failure value falls back to '' when unknown).
            awb_code (str | Unset): Assigned AWB number; present in both success and failure payloads.
            courier_company_id (int | Unset): Shiprocket courier id the AWB was assigned on; present in both success and
                failure payloads.
            courier_name (str | Unset): Courier name; present in both success and failure payloads.
            assigned_date_time (str | Unset): AWB assignment timestamp; present in both success and failure payloads.
            applied_weight (float | Unset): Success payload: weight applied to the shipment.
            cod (int | Unset): Success payload: 1 when the persisted order payment_method is COD, 0 otherwise.
            label_url (str | Unset): Success payload: generated label URL.
            manifest_url (str | Unset): Success payload: generated manifest URL.
            routing_code (str | Unset): Routing code for the shipment, set when the AWB is assigned; on failure it is
                recomputed for the failure payload.
            rto_routing_code (str | Unset): Success payload, optional: always set to '' by the AWB step.
            order_shipment_id (int | Unset): Success payload, optional: shipment id echoed when the AWB details had to be
                filled in from the stored shipment.
            action (str | Unset): Failure only: the wrapper step that was in progress, one of 'Initiated', 'Setting Token',
                'Token Set', 'Setting default response', 'Default response set', 'Adding pickup location', 'Pickup location
                added', 'Creating Order', 'Order created', 'Checking serviceability', 'Serviceability checked', 'Serviceability
                skipped (AWB already assigned)', 'Assigning AWB', 'AWB assigned', 'Generating label', 'Skipped Label printing',
                'Label generated', 'Generating pickup', 'Pickup already generated/queued - skipped', 'Pickup generated',
                'Generating manifest', 'Skipped Manifest generation', 'Skipped Manifest generation due to Future Pickup
                Booking', 'Manifest generated'.
            error_message (str | Unset): Failure only: the underlying error message.
     """

    pickup_location_added: int | Unset = UNSET
    pickup_location_id: int | Unset = UNSET
    pickup_location_error: str | Unset = UNSET
    order_created: int | Unset = UNSET
    order_created_message: str | Unset = UNSET
    order_creation_errors: CreateInternationalShipmentResponse200PayloadOrderCreationErrors | Unset = UNSET
    awb_generated: int | Unset = UNSET
    awb_assign_error: str | Unset = UNSET
    label_generated: int | Unset = UNSET
    label_generation_error: str | Unset = UNSET
    pickup_generated: int | Unset = UNSET
    pickup_generation_error: str | Unset = UNSET
    pickup_token_number: str | Unset = UNSET
    manifest_generated: int | Unset = UNSET
    manifest_generation_error: str | Unset = UNSET
    pickup_scheduled_date: str | Unset = UNSET
    pickup_booked_date: str | Unset = UNSET
    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: int | Unset = UNSET
    courier_name: str | Unset = UNSET
    assigned_date_time: str | Unset = UNSET
    applied_weight: float | Unset = UNSET
    cod: int | Unset = UNSET
    label_url: str | Unset = UNSET
    manifest_url: str | Unset = UNSET
    routing_code: str | Unset = UNSET
    rto_routing_code: str | Unset = UNSET
    order_shipment_id: int | Unset = UNSET
    action: str | Unset = UNSET
    error_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_international_shipment_response_200_payload_order_creation_errors import CreateInternationalShipmentResponse200PayloadOrderCreationErrors # noqa: PLC0415
        pickup_location_added = self.pickup_location_added

        pickup_location_id = self.pickup_location_id

        pickup_location_error = self.pickup_location_error

        order_created = self.order_created

        order_created_message = self.order_created_message

        order_creation_errors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order_creation_errors, Unset):
            order_creation_errors = self.order_creation_errors.to_dict()

        awb_generated = self.awb_generated

        awb_assign_error = self.awb_assign_error

        label_generated = self.label_generated

        label_generation_error = self.label_generation_error

        pickup_generated = self.pickup_generated

        pickup_generation_error = self.pickup_generation_error

        pickup_token_number = self.pickup_token_number

        manifest_generated = self.manifest_generated

        manifest_generation_error = self.manifest_generation_error

        pickup_scheduled_date = self.pickup_scheduled_date

        pickup_booked_date = self.pickup_booked_date

        order_id = self.order_id

        shipment_id = self.shipment_id

        awb_code = self.awb_code

        courier_company_id = self.courier_company_id

        courier_name = self.courier_name

        assigned_date_time = self.assigned_date_time

        applied_weight = self.applied_weight

        cod = self.cod

        label_url = self.label_url

        manifest_url = self.manifest_url

        routing_code = self.routing_code

        rto_routing_code = self.rto_routing_code

        order_shipment_id = self.order_shipment_id

        action = self.action

        error_message = self.error_message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pickup_location_added is not UNSET:
            field_dict["pickup_location_added"] = pickup_location_added
        if pickup_location_id is not UNSET:
            field_dict["pickup_location_id"] = pickup_location_id
        if pickup_location_error is not UNSET:
            field_dict["pickup_location_error"] = pickup_location_error
        if order_created is not UNSET:
            field_dict["order_created"] = order_created
        if order_created_message is not UNSET:
            field_dict["order_created_message"] = order_created_message
        if order_creation_errors is not UNSET:
            field_dict["order_creation_errors"] = order_creation_errors
        if awb_generated is not UNSET:
            field_dict["awb_generated"] = awb_generated
        if awb_assign_error is not UNSET:
            field_dict["awb_assign_error"] = awb_assign_error
        if label_generated is not UNSET:
            field_dict["label_generated"] = label_generated
        if label_generation_error is not UNSET:
            field_dict["label_generation_error"] = label_generation_error
        if pickup_generated is not UNSET:
            field_dict["pickup_generated"] = pickup_generated
        if pickup_generation_error is not UNSET:
            field_dict["pickup_generation_error"] = pickup_generation_error
        if pickup_token_number is not UNSET:
            field_dict["pickup_token_number"] = pickup_token_number
        if manifest_generated is not UNSET:
            field_dict["manifest_generated"] = manifest_generated
        if manifest_generation_error is not UNSET:
            field_dict["manifest_generation_error"] = manifest_generation_error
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
        if label_url is not UNSET:
            field_dict["label_url"] = label_url
        if manifest_url is not UNSET:
            field_dict["manifest_url"] = manifest_url
        if routing_code is not UNSET:
            field_dict["routing_code"] = routing_code
        if rto_routing_code is not UNSET:
            field_dict["rto_routing_code"] = rto_routing_code
        if order_shipment_id is not UNSET:
            field_dict["order_shipment_id"] = order_shipment_id
        if action is not UNSET:
            field_dict["action"] = action
        if error_message is not UNSET:
            field_dict["error_message"] = error_message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_international_shipment_response_200_payload_order_creation_errors import CreateInternationalShipmentResponse200PayloadOrderCreationErrors # noqa: PLC0415
        d = dict(src_dict)
        pickup_location_added = d.pop("pickup_location_added", UNSET)

        pickup_location_id = d.pop("pickup_location_id", UNSET)

        pickup_location_error = d.pop("pickup_location_error", UNSET)

        order_created = d.pop("order_created", UNSET)

        order_created_message = d.pop("order_created_message", UNSET)

        _order_creation_errors = d.pop("order_creation_errors", UNSET)
        order_creation_errors: CreateInternationalShipmentResponse200PayloadOrderCreationErrors | Unset
        if isinstance(_order_creation_errors,  Unset):
            order_creation_errors = UNSET
        else:
            order_creation_errors = CreateInternationalShipmentResponse200PayloadOrderCreationErrors.from_dict(_order_creation_errors)




        awb_generated = d.pop("awb_generated", UNSET)

        awb_assign_error = d.pop("awb_assign_error", UNSET)

        label_generated = d.pop("label_generated", UNSET)

        label_generation_error = d.pop("label_generation_error", UNSET)

        pickup_generated = d.pop("pickup_generated", UNSET)

        pickup_generation_error = d.pop("pickup_generation_error", UNSET)

        pickup_token_number = d.pop("pickup_token_number", UNSET)

        manifest_generated = d.pop("manifest_generated", UNSET)

        manifest_generation_error = d.pop("manifest_generation_error", UNSET)

        pickup_scheduled_date = d.pop("pickup_scheduled_date", UNSET)

        pickup_booked_date = d.pop("pickup_booked_date", UNSET)

        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        courier_company_id = d.pop("courier_company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        assigned_date_time = d.pop("assigned_date_time", UNSET)

        applied_weight = d.pop("applied_weight", UNSET)

        cod = d.pop("cod", UNSET)

        label_url = d.pop("label_url", UNSET)

        manifest_url = d.pop("manifest_url", UNSET)

        routing_code = d.pop("routing_code", UNSET)

        rto_routing_code = d.pop("rto_routing_code", UNSET)

        order_shipment_id = d.pop("order_shipment_id", UNSET)

        action = d.pop("action", UNSET)

        error_message = d.pop("error_message", UNSET)

        create_international_shipment_response_200_payload = cls(
            pickup_location_added=pickup_location_added,
            pickup_location_id=pickup_location_id,
            pickup_location_error=pickup_location_error,
            order_created=order_created,
            order_created_message=order_created_message,
            order_creation_errors=order_creation_errors,
            awb_generated=awb_generated,
            awb_assign_error=awb_assign_error,
            label_generated=label_generated,
            label_generation_error=label_generation_error,
            pickup_generated=pickup_generated,
            pickup_generation_error=pickup_generation_error,
            pickup_token_number=pickup_token_number,
            manifest_generated=manifest_generated,
            manifest_generation_error=manifest_generation_error,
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
            label_url=label_url,
            manifest_url=manifest_url,
            routing_code=routing_code,
            rto_routing_code=rto_routing_code,
            order_shipment_id=order_shipment_id,
            action=action,
            error_message=error_message,
        )


        create_international_shipment_response_200_payload.additional_properties = d
        return create_international_shipment_response_200_payload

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
