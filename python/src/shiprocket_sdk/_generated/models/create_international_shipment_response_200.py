from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_international_shipment_response_200_status import check_create_international_shipment_response_200_status
from ..models.create_international_shipment_response_200_status import CreateInternationalShipmentResponse200Status
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_international_shipment_response_200_payload import CreateInternationalShipmentResponse200Payload





T = TypeVar("T", bound="CreateInternationalShipmentResponse200")



@_attrs_define
class CreateInternationalShipmentResponse200:
    """ 
        Attributes:
            status (CreateInternationalShipmentResponse200Status | Unset): 1 when the wrapper pipeline completed, 0 when an
                exception aborted it.
            payload (CreateInternationalShipmentResponse200Payload | Unset): status=1: the accumulated per-step response
                data (the base keys, always present, plus any optional per-step keys below). status=0: only action,
                error_message, awb_code, courier_company_id, courier_name, assigned_date_time, routing_code and shipment_id.
     """

    status: CreateInternationalShipmentResponse200Status | Unset = UNSET
    payload: CreateInternationalShipmentResponse200Payload | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_international_shipment_response_200_payload import CreateInternationalShipmentResponse200Payload # noqa: PLC0415
        status: int | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        payload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payload, Unset):
            payload = self.payload.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if payload is not UNSET:
            field_dict["payload"] = payload

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_international_shipment_response_200_payload import CreateInternationalShipmentResponse200Payload # noqa: PLC0415
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: CreateInternationalShipmentResponse200Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_create_international_shipment_response_200_status(_status)




        _payload = d.pop("payload", UNSET)
        payload: CreateInternationalShipmentResponse200Payload | Unset
        if isinstance(_payload,  Unset):
            payload = UNSET
        else:
            payload = CreateInternationalShipmentResponse200Payload.from_dict(_payload)




        create_international_shipment_response_200 = cls(
            status=status,
            payload=payload,
        )


        create_international_shipment_response_200.additional_properties = d
        return create_international_shipment_response_200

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
