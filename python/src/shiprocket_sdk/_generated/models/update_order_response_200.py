from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateOrderResponse200")



@_attrs_define
class UpdateOrderResponse200:
    """ 
        Attributes:
            success (bool | Unset): False when the update could not be applied.
            partially_update (bool | Unset): True when some submitted keys were not in the allowed update list and the
                update did not fail.
            not_updated_fields (None | str | Unset): Comma-separated list of submitted keys that were ignored; null when
                every key was applied.
            order_id (int | None | Unset): Shiprocket internal order id.
            shipment_id (int | None | Unset): First shipment id for the order.
            new_order_status (None | str | Unset): Order status label after update.
            old_order_status (int | None | str | Unset): Order status before update (numeric code on normal path, label on
                the post-assignment path).
            awb_code (str | Unset): AWB of the shipment, empty string if not assigned.
            courier_company_id (int | str | Unset): Shiprocket courier id, empty string if not assigned.
            courier_name (str | Unset): Courier name, empty string if not assigned.
     """

    success: bool | Unset = UNSET
    partially_update: bool | Unset = UNSET
    not_updated_fields: None | str | Unset = UNSET
    order_id: int | None | Unset = UNSET
    shipment_id: int | None | Unset = UNSET
    new_order_status: None | str | Unset = UNSET
    old_order_status: int | None | str | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: int | str | Unset = UNSET
    courier_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        success = self.success

        partially_update = self.partially_update

        not_updated_fields: None | str | Unset
        if isinstance(self.not_updated_fields, Unset):
            not_updated_fields = UNSET
        else:
            not_updated_fields = self.not_updated_fields

        order_id: int | None | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        else:
            order_id = self.order_id

        shipment_id: int | None | Unset
        if isinstance(self.shipment_id, Unset):
            shipment_id = UNSET
        else:
            shipment_id = self.shipment_id

        new_order_status: None | str | Unset
        if isinstance(self.new_order_status, Unset):
            new_order_status = UNSET
        else:
            new_order_status = self.new_order_status

        old_order_status: int | None | str | Unset
        if isinstance(self.old_order_status, Unset):
            old_order_status = UNSET
        else:
            old_order_status = self.old_order_status

        awb_code = self.awb_code

        courier_company_id: int | str | Unset
        if isinstance(self.courier_company_id, Unset):
            courier_company_id = UNSET
        else:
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

        def _parse_not_updated_fields(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        not_updated_fields = _parse_not_updated_fields(d.pop("not_updated_fields", UNSET))


        def _parse_order_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_id = _parse_order_id(d.pop("order_id", UNSET))


        def _parse_shipment_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        shipment_id = _parse_shipment_id(d.pop("shipment_id", UNSET))


        def _parse_new_order_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_order_status = _parse_new_order_status(d.pop("new_order_status", UNSET))


        def _parse_old_order_status(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        old_order_status = _parse_old_order_status(d.pop("old_order_status", UNSET))


        awb_code = d.pop("awb_code", UNSET)

        def _parse_courier_company_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        courier_company_id = _parse_courier_company_id(d.pop("courier_company_id", UNSET))


        courier_name = d.pop("courier_name", UNSET)

        update_order_response_200 = cls(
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


        update_order_response_200.additional_properties = d
        return update_order_response_200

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
