from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateReturnShipmentResponse200DataReturnDetails")



@_attrs_define
class CreateReturnShipmentResponse200DataReturnDetails:
    """ 
        Attributes:
            shipment_id (int | Unset):
            order_id (int | Unset):
            awb_code (str | Unset):
            courier_company_id (int | Unset):
            courier_name (str | Unset):
            assigned_date_time (str | Unset):
            routing_code (str | Unset):
            is_qc_check (int | Unset):
     """

    shipment_id: int | Unset = UNSET
    order_id: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: int | Unset = UNSET
    courier_name: str | Unset = UNSET
    assigned_date_time: str | Unset = UNSET
    routing_code: str | Unset = UNSET
    is_qc_check: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id

        order_id = self.order_id

        awb_code = self.awb_code

        courier_company_id = self.courier_company_id

        courier_name = self.courier_name

        assigned_date_time = self.assigned_date_time

        routing_code = self.routing_code

        is_qc_check = self.is_qc_check


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if assigned_date_time is not UNSET:
            field_dict["assigned_date_time"] = assigned_date_time
        if routing_code is not UNSET:
            field_dict["routing_code"] = routing_code
        if is_qc_check is not UNSET:
            field_dict["is_qc_check"] = is_qc_check

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipment_id = d.pop("shipment_id", UNSET)

        order_id = d.pop("order_id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        courier_company_id = d.pop("courier_company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        assigned_date_time = d.pop("assigned_date_time", UNSET)

        routing_code = d.pop("routing_code", UNSET)

        is_qc_check = d.pop("is_qc_check", UNSET)

        create_return_shipment_response_200_data_return_details = cls(
            shipment_id=shipment_id,
            order_id=order_id,
            awb_code=awb_code,
            courier_company_id=courier_company_id,
            courier_name=courier_name,
            assigned_date_time=assigned_date_time,
            routing_code=routing_code,
            is_qc_check=is_qc_check,
        )


        create_return_shipment_response_200_data_return_details.additional_properties = d
        return create_return_shipment_response_200_data_return_details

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
