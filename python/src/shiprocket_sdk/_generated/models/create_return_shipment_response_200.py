from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_return_shipment_response_200_status import check_create_return_shipment_response_200_status
from ..models.create_return_shipment_response_200_status import CreateReturnShipmentResponse200Status
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_return_shipment_response_200_data import CreateReturnShipmentResponse200Data
  from ..models.create_return_shipment_response_200_payload import CreateReturnShipmentResponse200Payload





T = TypeVar("T", bound="CreateReturnShipmentResponse200")



@_attrs_define
class CreateReturnShipmentResponse200:
    """ 
        Attributes:
            status (CreateReturnShipmentResponse200Status | Unset): 1 on success, 0 on step failure or parallel-request
                rejection.
            payload (CreateReturnShipmentResponse200Payload | Unset): Present when status=1 (success / RTO-mapped) or on
                parallel-request rejection.
            data (CreateReturnShipmentResponse200Data | Unset): Present when status=0 due to a step failure inside the
                wrapper.
     """

    status: CreateReturnShipmentResponse200Status | Unset = UNSET
    payload: CreateReturnShipmentResponse200Payload | Unset = UNSET
    data: CreateReturnShipmentResponse200Data | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_return_shipment_response_200_data import CreateReturnShipmentResponse200Data # noqa: PLC0415
        from ..models.create_return_shipment_response_200_payload import CreateReturnShipmentResponse200Payload # noqa: PLC0415
        status: int | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        payload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payload, Unset):
            payload = self.payload.to_dict()

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if payload is not UNSET:
            field_dict["payload"] = payload
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_return_shipment_response_200_data import CreateReturnShipmentResponse200Data # noqa: PLC0415
        from ..models.create_return_shipment_response_200_payload import CreateReturnShipmentResponse200Payload # noqa: PLC0415
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: CreateReturnShipmentResponse200Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_create_return_shipment_response_200_status(_status)




        _payload = d.pop("payload", UNSET)
        payload: CreateReturnShipmentResponse200Payload | Unset
        if isinstance(_payload,  Unset):
            payload = UNSET
        else:
            payload = CreateReturnShipmentResponse200Payload.from_dict(_payload)




        _data = d.pop("data", UNSET)
        data: CreateReturnShipmentResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = CreateReturnShipmentResponse200Data.from_dict(_data)




        create_return_shipment_response_200 = cls(
            status=status,
            payload=payload,
            data=data,
        )


        create_return_shipment_response_200.additional_properties = d
        return create_return_shipment_response_200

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
