from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.awb_assignment_assigned_date_time import AwbAssignmentAssignedDateTime
  from ..models.awb_assignment_shipped_by import AwbAssignmentShippedBy





T = TypeVar("T", bound="AwbAssignment")



@_attrs_define
class AwbAssignment:
    """ Assignment details on success (awb_code, courier_company_id, courier_name, courier_brand_name, shipment_id,
    order_id, etc.). On failure contains courier_id and awb_assign_error.

        Attributes:
            courier_company_id (int | Unset):
            awb_code (str | Unset):
            cod (int | Unset):
            order_id (int | Unset):
            shipment_id (int | Unset):
            awb_code_status (int | Unset):
            assigned_date_time (AwbAssignmentAssignedDateTime | Unset):
            applied_weight (float | Unset):
            company_id (int | Unset):
            courier_name (str | Unset):
            child_courier_name (None | Unset):
            pickup_scheduled_date (str | Unset): Set for auto-pickup / hyperlocal couriers when pickup is scheduled at
                assignment time.
            routing_code (str | Unset):
            rto_routing_code (str | Unset):
            invoice_no (str | Unset):
            transporter_id (str | Unset):
            transporter_name (str | Unset):
            shipped_by (AwbAssignmentShippedBy | Unset):
            courier_brand_name (str | Unset):
            courier_id (str | Unset): Present on failure envelopes (wallet / courier exception).
            awb_assign_error (str | Unset): Failure reason when awb_assign_status is 0.
            freight_charges (Any | Unset):
            awb_barcode (Any | Unset): Base64-encoded PNG of the AWB barcode; present only when the request sent
                `is_barcode: true`.
     """

    courier_company_id: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    cod: int | Unset = UNSET
    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    awb_code_status: int | Unset = UNSET
    assigned_date_time: AwbAssignmentAssignedDateTime | Unset = UNSET
    applied_weight: float | Unset = UNSET
    company_id: int | Unset = UNSET
    courier_name: str | Unset = UNSET
    child_courier_name: None | Unset = UNSET
    pickup_scheduled_date: str | Unset = UNSET
    routing_code: str | Unset = UNSET
    rto_routing_code: str | Unset = UNSET
    invoice_no: str | Unset = UNSET
    transporter_id: str | Unset = UNSET
    transporter_name: str | Unset = UNSET
    shipped_by: AwbAssignmentShippedBy | Unset = UNSET
    courier_brand_name: str | Unset = UNSET
    courier_id: str | Unset = UNSET
    awb_assign_error: str | Unset = UNSET
    freight_charges: Any | Unset = UNSET
    awb_barcode: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.awb_assignment_assigned_date_time import AwbAssignmentAssignedDateTime # noqa: PLC0415
        from ..models.awb_assignment_shipped_by import AwbAssignmentShippedBy # noqa: PLC0415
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

        child_courier_name = self.child_courier_name

        pickup_scheduled_date = self.pickup_scheduled_date

        routing_code = self.routing_code

        rto_routing_code = self.rto_routing_code

        invoice_no = self.invoice_no

        transporter_id = self.transporter_id

        transporter_name = self.transporter_name

        shipped_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipped_by, Unset):
            shipped_by = self.shipped_by.to_dict()

        courier_brand_name = self.courier_brand_name

        courier_id = self.courier_id

        awb_assign_error = self.awb_assign_error

        freight_charges = self.freight_charges

        awb_barcode = self.awb_barcode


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
        if child_courier_name is not UNSET:
            field_dict["child_courier_name"] = child_courier_name
        if pickup_scheduled_date is not UNSET:
            field_dict["pickup_scheduled_date"] = pickup_scheduled_date
        if routing_code is not UNSET:
            field_dict["routing_code"] = routing_code
        if rto_routing_code is not UNSET:
            field_dict["rto_routing_code"] = rto_routing_code
        if invoice_no is not UNSET:
            field_dict["invoice_no"] = invoice_no
        if transporter_id is not UNSET:
            field_dict["transporter_id"] = transporter_id
        if transporter_name is not UNSET:
            field_dict["transporter_name"] = transporter_name
        if shipped_by is not UNSET:
            field_dict["shipped_by"] = shipped_by
        if courier_brand_name is not UNSET:
            field_dict["courier_brand_name"] = courier_brand_name
        if courier_id is not UNSET:
            field_dict["courier_id"] = courier_id
        if awb_assign_error is not UNSET:
            field_dict["awb_assign_error"] = awb_assign_error
        if freight_charges is not UNSET:
            field_dict["freight_charges"] = freight_charges
        if awb_barcode is not UNSET:
            field_dict["awb_barcode"] = awb_barcode

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.awb_assignment_assigned_date_time import AwbAssignmentAssignedDateTime # noqa: PLC0415
        from ..models.awb_assignment_shipped_by import AwbAssignmentShippedBy # noqa: PLC0415
        d = dict(src_dict)
        courier_company_id = d.pop("courier_company_id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        cod = d.pop("cod", UNSET)

        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        awb_code_status = d.pop("awb_code_status", UNSET)

        _assigned_date_time = d.pop("assigned_date_time", UNSET)
        assigned_date_time: AwbAssignmentAssignedDateTime | Unset
        if isinstance(_assigned_date_time,  Unset):
            assigned_date_time = UNSET
        else:
            assigned_date_time = AwbAssignmentAssignedDateTime.from_dict(_assigned_date_time)




        applied_weight = d.pop("applied_weight", UNSET)

        company_id = d.pop("company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        child_courier_name = d.pop("child_courier_name", UNSET)

        pickup_scheduled_date = d.pop("pickup_scheduled_date", UNSET)

        routing_code = d.pop("routing_code", UNSET)

        rto_routing_code = d.pop("rto_routing_code", UNSET)

        invoice_no = d.pop("invoice_no", UNSET)

        transporter_id = d.pop("transporter_id", UNSET)

        transporter_name = d.pop("transporter_name", UNSET)

        _shipped_by = d.pop("shipped_by", UNSET)
        shipped_by: AwbAssignmentShippedBy | Unset
        if isinstance(_shipped_by,  Unset):
            shipped_by = UNSET
        else:
            shipped_by = AwbAssignmentShippedBy.from_dict(_shipped_by)




        courier_brand_name = d.pop("courier_brand_name", UNSET)

        courier_id = d.pop("courier_id", UNSET)

        awb_assign_error = d.pop("awb_assign_error", UNSET)

        freight_charges = d.pop("freight_charges", UNSET)

        awb_barcode = d.pop("awb_barcode", UNSET)

        awb_assignment = cls(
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
            child_courier_name=child_courier_name,
            pickup_scheduled_date=pickup_scheduled_date,
            routing_code=routing_code,
            rto_routing_code=rto_routing_code,
            invoice_no=invoice_no,
            transporter_id=transporter_id,
            transporter_name=transporter_name,
            shipped_by=shipped_by,
            courier_brand_name=courier_brand_name,
            courier_id=courier_id,
            awb_assign_error=awb_assign_error,
            freight_charges=freight_charges,
            awb_barcode=awb_barcode,
        )


        awb_assignment.additional_properties = d
        return awb_assignment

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
