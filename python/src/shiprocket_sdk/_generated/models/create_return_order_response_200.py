from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateReturnOrderResponse200")



@_attrs_define
class CreateReturnOrderResponse200:
    """ 
        Attributes:
            order_id (int | Unset): Shiprocket internal id of the return order.
            shipment_id (int | Unset): Id of the first shipment created for the return, or null.
            status (str | Unset): Human-readable order status.
            status_code (int | Unset): Numeric order status code.
            company_name (str | Unset): Name of the seller's company.
            channel_order_id (str | Unset): Channel order id of the return order (present on new creation).
            is_qc_check (int | Unset): 1 when quality check is enabled for the order, else 0.
     """

    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    status: str | Unset = UNSET
    status_code: int | Unset = UNSET
    company_name: str | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    is_qc_check: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        shipment_id = self.shipment_id

        status = self.status

        status_code = self.status_code

        company_name = self.company_name

        channel_order_id = self.channel_order_id

        is_qc_check = self.is_qc_check


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if status is not UNSET:
            field_dict["status"] = status
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if is_qc_check is not UNSET:
            field_dict["is_qc_check"] = is_qc_check

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        status = d.pop("status", UNSET)

        status_code = d.pop("status_code", UNSET)

        company_name = d.pop("company_name", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        is_qc_check = d.pop("is_qc_check", UNSET)

        create_return_order_response_200 = cls(
            order_id=order_id,
            shipment_id=shipment_id,
            status=status,
            status_code=status_code,
            company_name=company_name,
            channel_order_id=channel_order_id,
            is_qc_check=is_qc_check,
        )


        create_return_order_response_200.additional_properties = d
        return create_return_order_response_200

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
