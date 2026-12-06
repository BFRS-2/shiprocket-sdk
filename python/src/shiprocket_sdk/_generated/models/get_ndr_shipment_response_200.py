from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_ndr_shipment_response_200_message import check_get_ndr_shipment_response_200_message
from ..models.get_ndr_shipment_response_200_message import GetNdrShipmentResponse200Message
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_ndr_shipment_response_200_data_item import GetNdrShipmentResponse200DataItem
  from ..models.get_ndr_shipment_response_200_meta import GetNdrShipmentResponse200Meta





T = TypeVar("T", bound="GetNdrShipmentResponse200")



@_attrs_define
class GetNdrShipmentResponse200:
    """ 
        Attributes:
            data (list[GetNdrShipmentResponse200DataItem] | Unset):
            meta (GetNdrShipmentResponse200Meta | Unset):
            message (GetNdrShipmentResponse200Message | Unset):
     """

    data: list[GetNdrShipmentResponse200DataItem] | Unset = UNSET
    meta: GetNdrShipmentResponse200Meta | Unset = UNSET
    message: GetNdrShipmentResponse200Message | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_ndr_shipment_response_200_data_item import GetNdrShipmentResponse200DataItem # noqa: PLC0415
        from ..models.get_ndr_shipment_response_200_meta import GetNdrShipmentResponse200Meta # noqa: PLC0415
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()

        message: str | Unset = UNSET
        if not isinstance(self.message, Unset):
            message = self.message



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if meta is not UNSET:
            field_dict["meta"] = meta
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_ndr_shipment_response_200_data_item import GetNdrShipmentResponse200DataItem # noqa: PLC0415
        from ..models.get_ndr_shipment_response_200_meta import GetNdrShipmentResponse200Meta # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[GetNdrShipmentResponse200DataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = GetNdrShipmentResponse200DataItem.from_dict(data_item_data)



                data.append(data_item)


        _meta = d.pop("meta", UNSET)
        meta: GetNdrShipmentResponse200Meta | Unset
        if isinstance(_meta,  Unset):
            meta = UNSET
        else:
            meta = GetNdrShipmentResponse200Meta.from_dict(_meta)




        _message = d.pop("message", UNSET)
        message: GetNdrShipmentResponse200Message | Unset
        if isinstance(_message,  Unset):
            message = UNSET
        else:
            message = check_get_ndr_shipment_response_200_message(_message)




        get_ndr_shipment_response_200 = cls(
            data=data,
            meta=meta,
            message=message,
        )


        get_ndr_shipment_response_200.additional_properties = d
        return get_ndr_shipment_response_200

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
