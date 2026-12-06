from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateOrderPickupLocationBody")



@_attrs_define
class UpdateOrderPickupLocationBody:
    """ 
        Attributes:
            order_id (list[int]): List of Shiprocket order IDs whose pickup address should be updated. Each order must
                belong to the caller's company and be in NEW, UNMAPPED, INVOICED, or ON_HOLD status. Required unless tab_type is
                'new'. Send an array; a single value fails with a server error.
            pickup_location (str): The name (nickname) of the existing pickup location you want to change the order to. An
                unknown name is rejected with 400 'Pickup Code does not exist'; a Shiprocket Fulfilment warehouse address cannot
                be selected.
            tab_type (str | Unset): When set to 'new' and order_id is omitted, the update is applied in the background to
                all your new orders instead of immediately. Ignored when order_id is supplied.
     """

    order_id: list[int]
    pickup_location: str
    tab_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id



        pickup_location = self.pickup_location

        tab_type = self.tab_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "pickup_location": pickup_location,
        })
        if tab_type is not UNSET:
            field_dict["tab_type"] = tab_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = cast(list[int], d.pop("order_id"))


        pickup_location = d.pop("pickup_location")

        tab_type = d.pop("tab_type", UNSET)

        update_order_pickup_location_body = cls(
            order_id=order_id,
            pickup_location=pickup_location,
            tab_type=tab_type,
        )


        update_order_pickup_location_body.additional_properties = d
        return update_order_pickup_location_body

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
