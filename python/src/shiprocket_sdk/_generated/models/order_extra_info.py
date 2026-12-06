from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderExtraInfo")



@_attrs_define
class OrderExtraInfo:
    """ Additional details saved with the order; the literal string "N/A" when there are none.

        Attributes:
            qc_check (int | Unset):
            qc_params (str | Unset):
            order_type (int | Unset):
            amazon_dg_status (bool | Unset):
            forward_order_id (str | Unset):
            bluedart_dg_status (bool | Unset):
            other_courier_dg_status (bool | Unset):
            insurace_opted_at_order_creation (bool | Unset):
     """

    qc_check: int | Unset = UNSET
    qc_params: str | Unset = UNSET
    order_type: int | Unset = UNSET
    amazon_dg_status: bool | Unset = UNSET
    forward_order_id: str | Unset = UNSET
    bluedart_dg_status: bool | Unset = UNSET
    other_courier_dg_status: bool | Unset = UNSET
    insurace_opted_at_order_creation: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        qc_check = self.qc_check

        qc_params = self.qc_params

        order_type = self.order_type

        amazon_dg_status = self.amazon_dg_status

        forward_order_id = self.forward_order_id

        bluedart_dg_status = self.bluedart_dg_status

        other_courier_dg_status = self.other_courier_dg_status

        insurace_opted_at_order_creation = self.insurace_opted_at_order_creation


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if qc_check is not UNSET:
            field_dict["qc_check"] = qc_check
        if qc_params is not UNSET:
            field_dict["qc_params"] = qc_params
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if amazon_dg_status is not UNSET:
            field_dict["amazon_dg_status"] = amazon_dg_status
        if forward_order_id is not UNSET:
            field_dict["forward_order_id"] = forward_order_id
        if bluedart_dg_status is not UNSET:
            field_dict["bluedart_dg_status"] = bluedart_dg_status
        if other_courier_dg_status is not UNSET:
            field_dict["other_courier_dg_status"] = other_courier_dg_status
        if insurace_opted_at_order_creation is not UNSET:
            field_dict["insurace_opted_at_order_creation"] = insurace_opted_at_order_creation

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        qc_check = d.pop("qc_check", UNSET)

        qc_params = d.pop("qc_params", UNSET)

        order_type = d.pop("order_type", UNSET)

        amazon_dg_status = d.pop("amazon_dg_status", UNSET)

        forward_order_id = d.pop("forward_order_id", UNSET)

        bluedart_dg_status = d.pop("bluedart_dg_status", UNSET)

        other_courier_dg_status = d.pop("other_courier_dg_status", UNSET)

        insurace_opted_at_order_creation = d.pop("insurace_opted_at_order_creation", UNSET)

        order_extra_info = cls(
            qc_check=qc_check,
            qc_params=qc_params,
            order_type=order_type,
            amazon_dg_status=amazon_dg_status,
            forward_order_id=forward_order_id,
            bluedart_dg_status=bluedart_dg_status,
            other_courier_dg_status=other_courier_dg_status,
            insurace_opted_at_order_creation=insurace_opted_at_order_creation,
        )


        order_extra_info.additional_properties = d
        return order_extra_info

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
