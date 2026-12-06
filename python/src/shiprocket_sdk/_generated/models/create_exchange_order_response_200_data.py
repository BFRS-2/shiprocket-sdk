from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_exchange_order_response_200_data_forward_orders import CreateExchangeOrderResponse200DataForwardOrders
  from ..models.create_exchange_order_response_200_data_return_orders import CreateExchangeOrderResponse200DataReturnOrders





T = TypeVar("T", bound="CreateExchangeOrderResponse200Data")



@_attrs_define
class CreateExchangeOrderResponse200Data:
    """ 
        Attributes:
            forward_orders (CreateExchangeOrderResponse200DataForwardOrders | Unset): Summary of the created forward
                (exchange) order.
            return_orders (CreateExchangeOrderResponse200DataReturnOrders | Unset): Summary of the created return order
                linked to the exchange.
     """

    forward_orders: CreateExchangeOrderResponse200DataForwardOrders | Unset = UNSET
    return_orders: CreateExchangeOrderResponse200DataReturnOrders | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_exchange_order_response_200_data_forward_orders import CreateExchangeOrderResponse200DataForwardOrders # noqa: PLC0415
        from ..models.create_exchange_order_response_200_data_return_orders import CreateExchangeOrderResponse200DataReturnOrders # noqa: PLC0415
        forward_orders: dict[str, Any] | Unset = UNSET
        if not isinstance(self.forward_orders, Unset):
            forward_orders = self.forward_orders.to_dict()

        return_orders: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_orders, Unset):
            return_orders = self.return_orders.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if forward_orders is not UNSET:
            field_dict["forward_orders"] = forward_orders
        if return_orders is not UNSET:
            field_dict["return_orders"] = return_orders

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_exchange_order_response_200_data_forward_orders import CreateExchangeOrderResponse200DataForwardOrders # noqa: PLC0415
        from ..models.create_exchange_order_response_200_data_return_orders import CreateExchangeOrderResponse200DataReturnOrders # noqa: PLC0415
        d = dict(src_dict)
        _forward_orders = d.pop("forward_orders", UNSET)
        forward_orders: CreateExchangeOrderResponse200DataForwardOrders | Unset
        if isinstance(_forward_orders,  Unset):
            forward_orders = UNSET
        else:
            forward_orders = CreateExchangeOrderResponse200DataForwardOrders.from_dict(_forward_orders)




        _return_orders = d.pop("return_orders", UNSET)
        return_orders: CreateExchangeOrderResponse200DataReturnOrders | Unset
        if isinstance(_return_orders,  Unset):
            return_orders = UNSET
        else:
            return_orders = CreateExchangeOrderResponse200DataReturnOrders.from_dict(_return_orders)




        create_exchange_order_response_200_data = cls(
            forward_orders=forward_orders,
            return_orders=return_orders,
        )


        create_exchange_order_response_200_data.additional_properties = d
        return create_exchange_order_response_200_data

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
