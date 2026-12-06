from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListReturnOrdersResponse200DataItemShipmentsItem")



@_attrs_define
class ListReturnOrdersResponse200DataItemShipmentsItem:
    """ 
        Attributes:
            isd_code (str | Unset):
            courier (str | Unset):
            sr_courier_id (int | str | Unset):
            weight (float | str | Unset):
            length (float | str | Unset):
            breadth (float | str | Unset):
            height (float | str | Unset):
            volumetric_weight (float | Unset):
            awb (str | Unset):
            etd (None | str | Unset):
     """

    isd_code: str | Unset = UNSET
    courier: str | Unset = UNSET
    sr_courier_id: int | str | Unset = UNSET
    weight: float | str | Unset = UNSET
    length: float | str | Unset = UNSET
    breadth: float | str | Unset = UNSET
    height: float | str | Unset = UNSET
    volumetric_weight: float | Unset = UNSET
    awb: str | Unset = UNSET
    etd: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        isd_code = self.isd_code

        courier = self.courier

        sr_courier_id: int | str | Unset
        if isinstance(self.sr_courier_id, Unset):
            sr_courier_id = UNSET
        else:
            sr_courier_id = self.sr_courier_id

        weight: float | str | Unset
        if isinstance(self.weight, Unset):
            weight = UNSET
        else:
            weight = self.weight

        length: float | str | Unset
        if isinstance(self.length, Unset):
            length = UNSET
        else:
            length = self.length

        breadth: float | str | Unset
        if isinstance(self.breadth, Unset):
            breadth = UNSET
        else:
            breadth = self.breadth

        height: float | str | Unset
        if isinstance(self.height, Unset):
            height = UNSET
        else:
            height = self.height

        volumetric_weight = self.volumetric_weight

        awb = self.awb

        etd: None | str | Unset
        if isinstance(self.etd, Unset):
            etd = UNSET
        else:
            etd = self.etd


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if courier is not UNSET:
            field_dict["courier"] = courier
        if sr_courier_id is not UNSET:
            field_dict["sr_courier_id"] = sr_courier_id
        if weight is not UNSET:
            field_dict["weight"] = weight
        if length is not UNSET:
            field_dict["length"] = length
        if breadth is not UNSET:
            field_dict["breadth"] = breadth
        if height is not UNSET:
            field_dict["height"] = height
        if volumetric_weight is not UNSET:
            field_dict["volumetric_weight"] = volumetric_weight
        if awb is not UNSET:
            field_dict["awb"] = awb
        if etd is not UNSET:
            field_dict["etd"] = etd

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        isd_code = d.pop("isd_code", UNSET)

        courier = d.pop("courier", UNSET)

        def _parse_sr_courier_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        sr_courier_id = _parse_sr_courier_id(d.pop("sr_courier_id", UNSET))


        def _parse_weight(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        weight = _parse_weight(d.pop("weight", UNSET))


        def _parse_length(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        length = _parse_length(d.pop("length", UNSET))


        def _parse_breadth(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        breadth = _parse_breadth(d.pop("breadth", UNSET))


        def _parse_height(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        height = _parse_height(d.pop("height", UNSET))


        volumetric_weight = d.pop("volumetric_weight", UNSET)

        awb = d.pop("awb", UNSET)

        def _parse_etd(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        etd = _parse_etd(d.pop("etd", UNSET))


        list_return_orders_response_200_data_item_shipments_item = cls(
            isd_code=isd_code,
            courier=courier,
            sr_courier_id=sr_courier_id,
            weight=weight,
            length=length,
            breadth=breadth,
            height=height,
            volumetric_weight=volumetric_weight,
            awb=awb,
            etd=etd,
        )


        list_return_orders_response_200_data_item_shipments_item.additional_properties = d
        return list_return_orders_response_200_data_item_shipments_item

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
