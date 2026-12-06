from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_forward_shipment_response_200_status import check_create_forward_shipment_response_200_status
from ..models.create_forward_shipment_response_200_status import CreateForwardShipmentResponse200Status
from typing import cast

if TYPE_CHECKING:
  from ..models.create_forward_shipment_response_200_payload import CreateForwardShipmentResponse200Payload





T = TypeVar("T", bound="CreateForwardShipmentResponse200")



@_attrs_define
class CreateForwardShipmentResponse200:
    """ 
        Attributes:
            status (CreateForwardShipmentResponse200Status): 1 = wrapper completed, 0 = a step failed or a parallel request
                is in progress.
            payload (CreateForwardShipmentResponse200Payload):
     """

    status: CreateForwardShipmentResponse200Status
    payload: CreateForwardShipmentResponse200Payload
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_forward_shipment_response_200_payload import CreateForwardShipmentResponse200Payload # noqa: PLC0415
        status: int = self.status

        payload = self.payload.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "payload": payload,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_forward_shipment_response_200_payload import CreateForwardShipmentResponse200Payload # noqa: PLC0415
        d = dict(src_dict)
        status = check_create_forward_shipment_response_200_status(d.pop("status"))




        payload = CreateForwardShipmentResponse200Payload.from_dict(d.pop("payload"))




        create_forward_shipment_response_200 = cls(
            status=status,
            payload=payload,
        )


        create_forward_shipment_response_200.additional_properties = d
        return create_forward_shipment_response_200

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
