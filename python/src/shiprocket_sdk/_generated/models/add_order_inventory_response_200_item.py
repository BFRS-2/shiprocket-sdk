from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.add_order_inventory_response_200_item_data import AddOrderInventoryResponse200ItemData





T = TypeVar("T", bound="AddOrderInventoryResponse200Item")



@_attrs_define
class AddOrderInventoryResponse200Item:
    """ 
        Attributes:
            data (AddOrderInventoryResponse200ItemData | Unset): Echo of the submitted entry.
            success (bool | Unset): true when inventory was allocated to the order product.
            message (str | Unset): One of: 'Successfully Fulfilled', 'Total quantity can not exceeds this value 99999999!',
                'Order Product SKU is not listed', 'Incorrect order_id or order status is no longer unfulfillable'.
     """

    data: AddOrderInventoryResponse200ItemData | Unset = UNSET
    success: bool | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.add_order_inventory_response_200_item_data import AddOrderInventoryResponse200ItemData # noqa: PLC0415
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        success = self.success

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if success is not UNSET:
            field_dict["success"] = success
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_order_inventory_response_200_item_data import AddOrderInventoryResponse200ItemData # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: AddOrderInventoryResponse200ItemData | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = AddOrderInventoryResponse200ItemData.from_dict(_data)




        success = d.pop("success", UNSET)

        message = d.pop("message", UNSET)

        add_order_inventory_response_200_item = cls(
            data=data,
            success=success,
            message=message,
        )


        add_order_inventory_response_200_item.additional_properties = d
        return add_order_inventory_response_200_item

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
