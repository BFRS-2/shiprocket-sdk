from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateInternationalOrderResponse200")



@_attrs_define
class UpdateInternationalOrderResponse200:
    """ 
        Attributes:
            success (bool | Unset):
            partially_update (bool | Unset):
            not_updated_fields (str | Unset):
            order_id (int | Unset):
            shipment_id (int | Unset):
            new_order_status (str | Unset):
            old_order_status (int | Unset):
            awb_code (str | Unset):
            courier_company_id (str | Unset):
            courier_name (str | Unset):
     """

    success: bool | Unset = UNSET
    partially_update: bool | Unset = UNSET
    not_updated_fields: str | Unset = UNSET
    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    new_order_status: str | Unset = UNSET
    old_order_status: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: str | Unset = UNSET
    courier_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        success = self.success

        partially_update = self.partially_update

        not_updated_fields = self.not_updated_fields

        order_id = self.order_id

        shipment_id = self.shipment_id

        new_order_status = self.new_order_status

        old_order_status = self.old_order_status

        awb_code = self.awb_code

        courier_company_id = self.courier_company_id

        courier_name = self.courier_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if success is not UNSET:
            field_dict["success"] = success
        if partially_update is not UNSET:
            field_dict["partially_update"] = partially_update
        if not_updated_fields is not UNSET:
            field_dict["not_updated_fields"] = not_updated_fields
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if new_order_status is not UNSET:
            field_dict["new_order_status"] = new_order_status
        if old_order_status is not UNSET:
            field_dict["old_order_status"] = old_order_status
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        partially_update = d.pop("partially_update", UNSET)

        not_updated_fields = d.pop("not_updated_fields", UNSET)

        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        new_order_status = d.pop("new_order_status", UNSET)

        old_order_status = d.pop("old_order_status", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        courier_company_id = d.pop("courier_company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        update_international_order_response_200 = cls(
            success=success,
            partially_update=partially_update,
            not_updated_fields=not_updated_fields,
            order_id=order_id,
            shipment_id=shipment_id,
            new_order_status=new_order_status,
            old_order_status=old_order_status,
            awb_code=awb_code,
            courier_company_id=courier_company_id,
            courier_name=courier_name,
        )


        update_international_order_response_200.additional_properties = d
        return update_international_order_response_200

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
