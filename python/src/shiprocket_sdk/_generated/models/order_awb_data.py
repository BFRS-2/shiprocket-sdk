from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.order_awb_data_charges import OrderAwbDataCharges





T = TypeVar("T", bound="OrderAwbData")



@_attrs_define
class OrderAwbData:
    """ 
        Attributes:
            awb (str | Unset):
            applied_weight (str | Unset):
            charged_weight (str | Unset):
            billed_weight (str | Unset):
            routing_code (str | Unset):
            rto_routing_code (str | Unset):
            charges (OrderAwbDataCharges | Unset):
     """

    awb: str | Unset = UNSET
    applied_weight: str | Unset = UNSET
    charged_weight: str | Unset = UNSET
    billed_weight: str | Unset = UNSET
    routing_code: str | Unset = UNSET
    rto_routing_code: str | Unset = UNSET
    charges: OrderAwbDataCharges | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_awb_data_charges import OrderAwbDataCharges # noqa: PLC0415
        awb = self.awb

        applied_weight = self.applied_weight

        charged_weight = self.charged_weight

        billed_weight = self.billed_weight

        routing_code = self.routing_code

        rto_routing_code = self.rto_routing_code

        charges: dict[str, Any] | Unset = UNSET
        if not isinstance(self.charges, Unset):
            charges = self.charges.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if awb is not UNSET:
            field_dict["awb"] = awb
        if applied_weight is not UNSET:
            field_dict["applied_weight"] = applied_weight
        if charged_weight is not UNSET:
            field_dict["charged_weight"] = charged_weight
        if billed_weight is not UNSET:
            field_dict["billed_weight"] = billed_weight
        if routing_code is not UNSET:
            field_dict["routing_code"] = routing_code
        if rto_routing_code is not UNSET:
            field_dict["rto_routing_code"] = rto_routing_code
        if charges is not UNSET:
            field_dict["charges"] = charges

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_awb_data_charges import OrderAwbDataCharges # noqa: PLC0415
        d = dict(src_dict)
        awb = d.pop("awb", UNSET)

        applied_weight = d.pop("applied_weight", UNSET)

        charged_weight = d.pop("charged_weight", UNSET)

        billed_weight = d.pop("billed_weight", UNSET)

        routing_code = d.pop("routing_code", UNSET)

        rto_routing_code = d.pop("rto_routing_code", UNSET)

        _charges = d.pop("charges", UNSET)
        charges: OrderAwbDataCharges | Unset
        if isinstance(_charges,  Unset):
            charges = UNSET
        else:
            charges = OrderAwbDataCharges.from_dict(_charges)




        order_awb_data = cls(
            awb=awb,
            applied_weight=applied_weight,
            charged_weight=charged_weight,
            billed_weight=billed_weight,
            routing_code=routing_code,
            rto_routing_code=rto_routing_code,
            charges=charges,
        )


        order_awb_data.additional_properties = d
        return order_awb_data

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
