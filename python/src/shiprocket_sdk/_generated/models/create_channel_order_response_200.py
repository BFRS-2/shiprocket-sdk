from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateChannelOrderResponse200")



@_attrs_define
class CreateChannelOrderResponse200:
    """ 
        Attributes:
            order_id (int | Unset): Shiprocket order id.
            shipment_id (int | Unset): Id of the shipment created for the order.
            status (str | Unset): Human-readable order status label (e.g. NEW).
            status_code (int | Unset): Numeric order status code.
     """

    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    status: str | Unset = UNSET
    status_code: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        shipment_id = self.shipment_id

        status = self.status

        status_code = self.status_code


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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        status = d.pop("status", UNSET)

        status_code = d.pop("status_code", UNSET)

        create_channel_order_response_200 = cls(
            order_id=order_id,
            shipment_id=shipment_id,
            status=status,
            status_code=status_code,
        )


        create_channel_order_response_200.additional_properties = d
        return create_channel_order_response_200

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
