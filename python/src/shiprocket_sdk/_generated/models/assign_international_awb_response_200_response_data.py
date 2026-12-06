from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.assign_international_awb_response_200_response_data_assigned_date_time import AssignInternationalAwbResponse200ResponseDataAssignedDateTime





T = TypeVar("T", bound="AssignInternationalAwbResponse200ResponseData")



@_attrs_define
class AssignInternationalAwbResponse200ResponseData:
    """ Assignment payload on success. On some failure paths the courier adapter returns a plain string here instead of an
    object.

        Attributes:
            courier_company_id (int | Unset): Courier company the AWB was generated with.
            awb_code (str | Unset): Generated air waybill number.
            cod (int | Unset): 1 when the shipment is cash-on-delivery.
            order_id (int | Unset): Shiprocket order id.
            shipment_id (int | Unset): Shiprocket shipment id.
            awb_code_status (int | Unset): AWB record status flag.
            assigned_date_time (AssignInternationalAwbResponse200ResponseDataAssignedDateTime | Unset):
            applied_weight (float | Unset): Billable weight (max of actual and volumetric weight) in kg.
            company_id (int | Unset): Seller company id the shipment belongs to.
            courier_name (str | Unset): Courier service name.
            routing_code (str | Unset): Courier routing code, when the courier returns one.
            awb_assign_error (str | Unset): Failure detail when awb_assign_status is 0.
            freight_percentage (str | Unset): Freight percentage applied to the shipment.
            flat_charges (str | Unset): Flat charges applied to the shipment.
            applied_weight_amount (float | Unset): Freight amount charged for the applied weight.
            id (int | Unset): AWB record id.
            courier_brand_name (str | Unset): Courier brand name shown to the seller.
            courier_id (str | Unset): Courier id echoed back on failure responses.
            pickup_status (int | Unset): Set when a return (reverse) courier was assigned and its pickup was scheduled
                automatically with a pickup date.
            pickup_scheduled_date (str | Unset): Pickup date returned by the auto-pickup flow.
     """

    courier_company_id: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    cod: int | Unset = UNSET
    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    awb_code_status: int | Unset = UNSET
    assigned_date_time: AssignInternationalAwbResponse200ResponseDataAssignedDateTime | Unset = UNSET
    applied_weight: float | Unset = UNSET
    company_id: int | Unset = UNSET
    courier_name: str | Unset = UNSET
    routing_code: str | Unset = UNSET
    awb_assign_error: str | Unset = UNSET
    freight_percentage: str | Unset = UNSET
    flat_charges: str | Unset = UNSET
    applied_weight_amount: float | Unset = UNSET
    id: int | Unset = UNSET
    courier_brand_name: str | Unset = UNSET
    courier_id: str | Unset = UNSET
    pickup_status: int | Unset = UNSET
    pickup_scheduled_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.assign_international_awb_response_200_response_data_assigned_date_time import AssignInternationalAwbResponse200ResponseDataAssignedDateTime # noqa: PLC0415
        courier_company_id = self.courier_company_id

        awb_code = self.awb_code

        cod = self.cod

        order_id = self.order_id

        shipment_id = self.shipment_id

        awb_code_status = self.awb_code_status

        assigned_date_time: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assigned_date_time, Unset):
            assigned_date_time = self.assigned_date_time.to_dict()

        applied_weight = self.applied_weight

        company_id = self.company_id

        courier_name = self.courier_name

        routing_code = self.routing_code

        awb_assign_error = self.awb_assign_error

        freight_percentage = self.freight_percentage

        flat_charges = self.flat_charges

        applied_weight_amount = self.applied_weight_amount

        id = self.id

        courier_brand_name = self.courier_brand_name

        courier_id = self.courier_id

        pickup_status = self.pickup_status

        pickup_scheduled_date = self.pickup_scheduled_date


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if cod is not UNSET:
            field_dict["cod"] = cod
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if awb_code_status is not UNSET:
            field_dict["awb_code_status"] = awb_code_status
        if assigned_date_time is not UNSET:
            field_dict["assigned_date_time"] = assigned_date_time
        if applied_weight is not UNSET:
            field_dict["applied_weight"] = applied_weight
        if company_id is not UNSET:
            field_dict["company_id"] = company_id
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if routing_code is not UNSET:
            field_dict["routing_code"] = routing_code
        if awb_assign_error is not UNSET:
            field_dict["awb_assign_error"] = awb_assign_error
        if freight_percentage is not UNSET:
            field_dict["freight_percentage"] = freight_percentage
        if flat_charges is not UNSET:
            field_dict["flat_charges"] = flat_charges
        if applied_weight_amount is not UNSET:
            field_dict["applied_weight_amount"] = applied_weight_amount
        if id is not UNSET:
            field_dict["id"] = id
        if courier_brand_name is not UNSET:
            field_dict["courier_brand_name"] = courier_brand_name
        if courier_id is not UNSET:
            field_dict["courier_id"] = courier_id
        if pickup_status is not UNSET:
            field_dict["pickup_status"] = pickup_status
        if pickup_scheduled_date is not UNSET:
            field_dict["pickup_scheduled_date"] = pickup_scheduled_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.assign_international_awb_response_200_response_data_assigned_date_time import AssignInternationalAwbResponse200ResponseDataAssignedDateTime # noqa: PLC0415
        d = dict(src_dict)
        courier_company_id = d.pop("courier_company_id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        cod = d.pop("cod", UNSET)

        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        awb_code_status = d.pop("awb_code_status", UNSET)

        _assigned_date_time = d.pop("assigned_date_time", UNSET)
        assigned_date_time: AssignInternationalAwbResponse200ResponseDataAssignedDateTime | Unset
        if isinstance(_assigned_date_time,  Unset):
            assigned_date_time = UNSET
        else:
            assigned_date_time = AssignInternationalAwbResponse200ResponseDataAssignedDateTime.from_dict(_assigned_date_time)




        applied_weight = d.pop("applied_weight", UNSET)

        company_id = d.pop("company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        routing_code = d.pop("routing_code", UNSET)

        awb_assign_error = d.pop("awb_assign_error", UNSET)

        freight_percentage = d.pop("freight_percentage", UNSET)

        flat_charges = d.pop("flat_charges", UNSET)

        applied_weight_amount = d.pop("applied_weight_amount", UNSET)

        id = d.pop("id", UNSET)

        courier_brand_name = d.pop("courier_brand_name", UNSET)

        courier_id = d.pop("courier_id", UNSET)

        pickup_status = d.pop("pickup_status", UNSET)

        pickup_scheduled_date = d.pop("pickup_scheduled_date", UNSET)

        assign_international_awb_response_200_response_data = cls(
            courier_company_id=courier_company_id,
            awb_code=awb_code,
            cod=cod,
            order_id=order_id,
            shipment_id=shipment_id,
            awb_code_status=awb_code_status,
            assigned_date_time=assigned_date_time,
            applied_weight=applied_weight,
            company_id=company_id,
            courier_name=courier_name,
            routing_code=routing_code,
            awb_assign_error=awb_assign_error,
            freight_percentage=freight_percentage,
            flat_charges=flat_charges,
            applied_weight_amount=applied_weight_amount,
            id=id,
            courier_brand_name=courier_brand_name,
            courier_id=courier_id,
            pickup_status=pickup_status,
            pickup_scheduled_date=pickup_scheduled_date,
        )


        assign_international_awb_response_200_response_data.additional_properties = d
        return assign_international_awb_response_200_response_data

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
