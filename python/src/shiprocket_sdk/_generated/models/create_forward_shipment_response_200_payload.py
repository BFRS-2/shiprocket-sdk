from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_forward_shipment_response_200_payload_amazon_shipment_response import CreateForwardShipmentResponse200PayloadAmazonShipmentResponse
  from ..models.create_forward_shipment_response_200_payload_assigned_date_time import CreateForwardShipmentResponse200PayloadAssignedDateTime
  from ..models.create_forward_shipment_response_200_payload_mps_details import CreateForwardShipmentResponse200PayloadMpsDetails
  from ..models.create_forward_shipment_response_200_payload_order_creation_errors import CreateForwardShipmentResponse200PayloadOrderCreationErrors





T = TypeVar("T", bound="CreateForwardShipmentResponse200Payload")



@_attrs_define
class CreateForwardShipmentResponse200Payload:
    """ 
        Attributes:
            pickup_location_added (int | Unset): 1 if vendor_details pickup address was created.
            order_created (int | Unset):
            awb_generated (int | Unset):
            label_generated (int | Unset):
            pickup_generated (int | Unset):
            manifest_generated (int | Unset):
            pickup_scheduled_date (str | Unset):
            pickup_booked_date (None | str | Unset):
            order_id (int | Unset): Shiprocket order id.
            shipment_id (int | Unset): Shiprocket shipment id.
            awb_code (str | Unset):
            courier_company_id (int | Unset):
            courier_name (str | Unset):
            assigned_date_time (CreateForwardShipmentResponse200PayloadAssignedDateTime | Unset): Assignment timestamp as
                returned by the AWB step.
            applied_weight (float | Unset):
            cod (int | Unset):
            label_url (str | Unset):
            manifest_url (str | Unset):
            routing_code (str | Unset):
            rto_routing_code (str | Unset):
            pickup_token_number (str | Unset):
            action (str | Unset): On status=0: the step that failed, or 'PARALLEL REQUEST BEING PROCESSED'.
            error_message (str | Unset): On status=0: failure reason.
            order_shipment_id (int | Unset):
            channel_order_id (str | Unset):
            courier_brand_name (str | Unset):
            edd_stamp (str | Unset):
            mode (str | Unset):
            shipping_method (str | Unset):
            response_date_time (str | Unset):
            is_return (int | Unset):
            mps_details (CreateForwardShipmentResponse200PayloadMpsDetails | Unset):
            amazon_shipment_response (CreateForwardShipmentResponse200PayloadAmazonShipmentResponse | Unset):
            address_risk (str | Unset):
            rto_risk (str | Unset): Null unless the rto_score VAS is subscribed.
            rto_score (str | Unset): Null unless the rto_score VAS is subscribed.
            order_created_message (str | Unset):
            order_creation_errors (CreateForwardShipmentResponse200PayloadOrderCreationErrors | Unset):
            awb_assign_error (str | Unset):
            label_generation_error (str | Unset):
            pickup_generation_error (str | Unset):
            manifest_generation_error (str | Unset):
     """

    pickup_location_added: int | Unset = UNSET
    order_created: int | Unset = UNSET
    awb_generated: int | Unset = UNSET
    label_generated: int | Unset = UNSET
    pickup_generated: int | Unset = UNSET
    manifest_generated: int | Unset = UNSET
    pickup_scheduled_date: str | Unset = UNSET
    pickup_booked_date: None | str | Unset = UNSET
    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: int | Unset = UNSET
    courier_name: str | Unset = UNSET
    assigned_date_time: CreateForwardShipmentResponse200PayloadAssignedDateTime | Unset = UNSET
    applied_weight: float | Unset = UNSET
    cod: int | Unset = UNSET
    label_url: str | Unset = UNSET
    manifest_url: str | Unset = UNSET
    routing_code: str | Unset = UNSET
    rto_routing_code: str | Unset = UNSET
    pickup_token_number: str | Unset = UNSET
    action: str | Unset = UNSET
    error_message: str | Unset = UNSET
    order_shipment_id: int | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    courier_brand_name: str | Unset = UNSET
    edd_stamp: str | Unset = UNSET
    mode: str | Unset = UNSET
    shipping_method: str | Unset = UNSET
    response_date_time: str | Unset = UNSET
    is_return: int | Unset = UNSET
    mps_details: CreateForwardShipmentResponse200PayloadMpsDetails | Unset = UNSET
    amazon_shipment_response: CreateForwardShipmentResponse200PayloadAmazonShipmentResponse | Unset = UNSET
    address_risk: str | Unset = UNSET
    rto_risk: str | Unset = UNSET
    rto_score: str | Unset = UNSET
    order_created_message: str | Unset = UNSET
    order_creation_errors: CreateForwardShipmentResponse200PayloadOrderCreationErrors | Unset = UNSET
    awb_assign_error: str | Unset = UNSET
    label_generation_error: str | Unset = UNSET
    pickup_generation_error: str | Unset = UNSET
    manifest_generation_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_forward_shipment_response_200_payload_amazon_shipment_response import CreateForwardShipmentResponse200PayloadAmazonShipmentResponse # noqa: PLC0415
        from ..models.create_forward_shipment_response_200_payload_assigned_date_time import CreateForwardShipmentResponse200PayloadAssignedDateTime # noqa: PLC0415
        from ..models.create_forward_shipment_response_200_payload_mps_details import CreateForwardShipmentResponse200PayloadMpsDetails # noqa: PLC0415
        from ..models.create_forward_shipment_response_200_payload_order_creation_errors import CreateForwardShipmentResponse200PayloadOrderCreationErrors # noqa: PLC0415
        pickup_location_added = self.pickup_location_added

        order_created = self.order_created

        awb_generated = self.awb_generated

        label_generated = self.label_generated

        pickup_generated = self.pickup_generated

        manifest_generated = self.manifest_generated

        pickup_scheduled_date = self.pickup_scheduled_date

        pickup_booked_date: None | str | Unset
        if isinstance(self.pickup_booked_date, Unset):
            pickup_booked_date = UNSET
        else:
            pickup_booked_date = self.pickup_booked_date

        order_id = self.order_id

        shipment_id = self.shipment_id

        awb_code = self.awb_code

        courier_company_id = self.courier_company_id

        courier_name = self.courier_name

        assigned_date_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assigned_date_time, Unset):
            assigned_date_time = self.assigned_date_time.to_dict()

        applied_weight = self.applied_weight

        cod = self.cod

        label_url = self.label_url

        manifest_url = self.manifest_url

        routing_code = self.routing_code

        rto_routing_code = self.rto_routing_code

        pickup_token_number = self.pickup_token_number

        action = self.action

        error_message = self.error_message

        order_shipment_id = self.order_shipment_id

        channel_order_id = self.channel_order_id

        courier_brand_name = self.courier_brand_name

        edd_stamp = self.edd_stamp

        mode = self.mode

        shipping_method = self.shipping_method

        response_date_time = self.response_date_time

        is_return = self.is_return

        mps_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mps_details, Unset):
            mps_details = self.mps_details.to_dict()

        amazon_shipment_response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amazon_shipment_response, Unset):
            amazon_shipment_response = self.amazon_shipment_response.to_dict()

        address_risk = self.address_risk

        rto_risk = self.rto_risk

        rto_score = self.rto_score

        order_created_message = self.order_created_message

        order_creation_errors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order_creation_errors, Unset):
            order_creation_errors = self.order_creation_errors.to_dict()

        awb_assign_error = self.awb_assign_error

        label_generation_error = self.label_generation_error

        pickup_generation_error = self.pickup_generation_error

        manifest_generation_error = self.manifest_generation_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pickup_location_added is not UNSET:
            field_dict["pickup_location_added"] = pickup_location_added
        if order_created is not UNSET:
            field_dict["order_created"] = order_created
        if awb_generated is not UNSET:
            field_dict["awb_generated"] = awb_generated
        if label_generated is not UNSET:
            field_dict["label_generated"] = label_generated
        if pickup_generated is not UNSET:
            field_dict["pickup_generated"] = pickup_generated
        if manifest_generated is not UNSET:
            field_dict["manifest_generated"] = manifest_generated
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
        if pickup_token_number is not UNSET:
            field_dict["pickup_token_number"] = pickup_token_number
        if action is not UNSET:
            field_dict["action"] = action
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if order_shipment_id is not UNSET:
            field_dict["order_shipment_id"] = order_shipment_id
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if courier_brand_name is not UNSET:
            field_dict["courier_brand_name"] = courier_brand_name
        if edd_stamp is not UNSET:
            field_dict["edd_stamp"] = edd_stamp
        if mode is not UNSET:
            field_dict["mode"] = mode
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if response_date_time is not UNSET:
            field_dict["response_date_time"] = response_date_time
        if is_return is not UNSET:
            field_dict["is_return"] = is_return
        if mps_details is not UNSET:
            field_dict["mps_details"] = mps_details
        if amazon_shipment_response is not UNSET:
            field_dict["amazon_shipment_response"] = amazon_shipment_response
        if address_risk is not UNSET:
            field_dict["address_risk"] = address_risk
        if rto_risk is not UNSET:
            field_dict["rto_risk"] = rto_risk
        if rto_score is not UNSET:
            field_dict["rto_score"] = rto_score
        if order_created_message is not UNSET:
            field_dict["order_created_message"] = order_created_message
        if order_creation_errors is not UNSET:
            field_dict["order_creation_errors"] = order_creation_errors
        if awb_assign_error is not UNSET:
            field_dict["awb_assign_error"] = awb_assign_error
        if label_generation_error is not UNSET:
            field_dict["label_generation_error"] = label_generation_error
        if pickup_generation_error is not UNSET:
            field_dict["pickup_generation_error"] = pickup_generation_error
        if manifest_generation_error is not UNSET:
            field_dict["manifest_generation_error"] = manifest_generation_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_forward_shipment_response_200_payload_amazon_shipment_response import CreateForwardShipmentResponse200PayloadAmazonShipmentResponse # noqa: PLC0415
        from ..models.create_forward_shipment_response_200_payload_assigned_date_time import CreateForwardShipmentResponse200PayloadAssignedDateTime # noqa: PLC0415
        from ..models.create_forward_shipment_response_200_payload_mps_details import CreateForwardShipmentResponse200PayloadMpsDetails # noqa: PLC0415
        from ..models.create_forward_shipment_response_200_payload_order_creation_errors import CreateForwardShipmentResponse200PayloadOrderCreationErrors # noqa: PLC0415
        d = dict(src_dict)
        pickup_location_added = d.pop("pickup_location_added", UNSET)

        order_created = d.pop("order_created", UNSET)

        awb_generated = d.pop("awb_generated", UNSET)

        label_generated = d.pop("label_generated", UNSET)

        pickup_generated = d.pop("pickup_generated", UNSET)

        manifest_generated = d.pop("manifest_generated", UNSET)

        pickup_scheduled_date = d.pop("pickup_scheduled_date", UNSET)

        def _parse_pickup_booked_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pickup_booked_date = _parse_pickup_booked_date(d.pop("pickup_booked_date", UNSET))


        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        courier_company_id = d.pop("courier_company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        _assigned_date_time = d.pop("assigned_date_time", UNSET)
        assigned_date_time: CreateForwardShipmentResponse200PayloadAssignedDateTime | Unset
        if isinstance(_assigned_date_time,  Unset):
            assigned_date_time = UNSET
        else:
            assigned_date_time = CreateForwardShipmentResponse200PayloadAssignedDateTime.from_dict(_assigned_date_time)




        applied_weight = d.pop("applied_weight", UNSET)

        cod = d.pop("cod", UNSET)

        label_url = d.pop("label_url", UNSET)

        manifest_url = d.pop("manifest_url", UNSET)

        routing_code = d.pop("routing_code", UNSET)

        rto_routing_code = d.pop("rto_routing_code", UNSET)

        pickup_token_number = d.pop("pickup_token_number", UNSET)

        action = d.pop("action", UNSET)

        error_message = d.pop("error_message", UNSET)

        order_shipment_id = d.pop("order_shipment_id", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        courier_brand_name = d.pop("courier_brand_name", UNSET)

        edd_stamp = d.pop("edd_stamp", UNSET)

        mode = d.pop("mode", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        response_date_time = d.pop("response_date_time", UNSET)

        is_return = d.pop("is_return", UNSET)

        _mps_details = d.pop("mps_details", UNSET)
        mps_details: CreateForwardShipmentResponse200PayloadMpsDetails | Unset
        if isinstance(_mps_details,  Unset):
            mps_details = UNSET
        else:
            mps_details = CreateForwardShipmentResponse200PayloadMpsDetails.from_dict(_mps_details)




        _amazon_shipment_response = d.pop("amazon_shipment_response", UNSET)
        amazon_shipment_response: CreateForwardShipmentResponse200PayloadAmazonShipmentResponse | Unset
        if isinstance(_amazon_shipment_response,  Unset):
            amazon_shipment_response = UNSET
        else:
            amazon_shipment_response = CreateForwardShipmentResponse200PayloadAmazonShipmentResponse.from_dict(_amazon_shipment_response)




        address_risk = d.pop("address_risk", UNSET)

        rto_risk = d.pop("rto_risk", UNSET)

        rto_score = d.pop("rto_score", UNSET)

        order_created_message = d.pop("order_created_message", UNSET)

        _order_creation_errors = d.pop("order_creation_errors", UNSET)
        order_creation_errors: CreateForwardShipmentResponse200PayloadOrderCreationErrors | Unset
        if isinstance(_order_creation_errors,  Unset):
            order_creation_errors = UNSET
        else:
            order_creation_errors = CreateForwardShipmentResponse200PayloadOrderCreationErrors.from_dict(_order_creation_errors)




        awb_assign_error = d.pop("awb_assign_error", UNSET)

        label_generation_error = d.pop("label_generation_error", UNSET)

        pickup_generation_error = d.pop("pickup_generation_error", UNSET)

        manifest_generation_error = d.pop("manifest_generation_error", UNSET)

        create_forward_shipment_response_200_payload = cls(
            pickup_location_added=pickup_location_added,
            order_created=order_created,
            awb_generated=awb_generated,
            label_generated=label_generated,
            pickup_generated=pickup_generated,
            manifest_generated=manifest_generated,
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
            pickup_token_number=pickup_token_number,
            action=action,
            error_message=error_message,
            order_shipment_id=order_shipment_id,
            channel_order_id=channel_order_id,
            courier_brand_name=courier_brand_name,
            edd_stamp=edd_stamp,
            mode=mode,
            shipping_method=shipping_method,
            response_date_time=response_date_time,
            is_return=is_return,
            mps_details=mps_details,
            amazon_shipment_response=amazon_shipment_response,
            address_risk=address_risk,
            rto_risk=rto_risk,
            rto_score=rto_score,
            order_created_message=order_created_message,
            order_creation_errors=order_creation_errors,
            awb_assign_error=awb_assign_error,
            label_generation_error=label_generation_error,
            pickup_generation_error=pickup_generation_error,
            manifest_generation_error=manifest_generation_error,
        )


        create_forward_shipment_response_200_payload.additional_properties = d
        return create_forward_shipment_response_200_payload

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
