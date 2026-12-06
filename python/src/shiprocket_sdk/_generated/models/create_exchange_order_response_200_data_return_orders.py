from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateExchangeOrderResponse200DataReturnOrders")



@_attrs_define
class CreateExchangeOrderResponse200DataReturnOrders:
    """ Summary of the created return order linked to the exchange.

        Attributes:
            order_id (int | Unset): Shiprocket order ID of the return order.
            channel_order_id (None | str | Unset): Channel order ID (return_order_id).
            shipment_id (int | None | Unset): Shipment ID of the return order, null if none.
            status (str | Unset): Human-readable order status.
            status_code (int | Unset): Numeric order status code.
            awb_code (str | Unset): AWB if assigned, else empty string.
            courier_company_id (int | str | Unset): Shiprocket courier ID (integer) if assigned, else empty string.
            courier_name (str | Unset): Courier name if assigned, else empty string.
     """

    order_id: int | Unset = UNSET
    channel_order_id: None | str | Unset = UNSET
    shipment_id: int | None | Unset = UNSET
    status: str | Unset = UNSET
    status_code: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: int | str | Unset = UNSET
    courier_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        channel_order_id: None | str | Unset
        if isinstance(self.channel_order_id, Unset):
            channel_order_id = UNSET
        else:
            channel_order_id = self.channel_order_id

        shipment_id: int | None | Unset
        if isinstance(self.shipment_id, Unset):
            shipment_id = UNSET
        else:
            shipment_id = self.shipment_id

        status = self.status

        status_code = self.status_code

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
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if status is not UNSET:
            field_dict["status"] = status
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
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
        order_id = d.pop("order_id", UNSET)

        def _parse_channel_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_order_id = _parse_channel_order_id(d.pop("channel_order_id", UNSET))


        def _parse_shipment_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        shipment_id = _parse_shipment_id(d.pop("shipment_id", UNSET))


        status = d.pop("status", UNSET)

        status_code = d.pop("status_code", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        def _parse_courier_company_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        courier_company_id = _parse_courier_company_id(d.pop("courier_company_id", UNSET))


        courier_name = d.pop("courier_name", UNSET)

        create_exchange_order_response_200_data_return_orders = cls(
            order_id=order_id,
            channel_order_id=channel_order_id,
            shipment_id=shipment_id,
            status=status,
            status_code=status_code,
            awb_code=awb_code,
            courier_company_id=courier_company_id,
            courier_name=courier_name,
        )


        create_exchange_order_response_200_data_return_orders.additional_properties = d
        return create_exchange_order_response_200_data_return_orders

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
