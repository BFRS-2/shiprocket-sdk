from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.map_order_products_response_200_item_data import MapOrderProductsResponse200ItemData





T = TypeVar("T", bound="MapOrderProductsResponse200Item")



@_attrs_define
class MapOrderProductsResponse200Item:
    """ 
        Attributes:
            data (MapOrderProductsResponse200ItemData | Unset): The submitted mapping item echoed back verbatim (including
                any extra keys).
            status_code (int | Unset): On success, the resulting status of the submitted order product (2 fulfillable, 3
                unfulfillable, 8 partially blocked); 0 on failure.
            success (bool | Unset): True when the order product was mapped and inventory assigned.
            message (str | Unset): Outcome message for this item (typo 'Sucessfully' is verbatim from source).
     """

    data: MapOrderProductsResponse200ItemData | Unset = UNSET
    status_code: int | Unset = UNSET
    success: bool | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.map_order_products_response_200_item_data import MapOrderProductsResponse200ItemData # noqa: PLC0415
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        status_code = self.status_code

        success = self.success

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if success is not UNSET:
            field_dict["success"] = success
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.map_order_products_response_200_item_data import MapOrderProductsResponse200ItemData # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: MapOrderProductsResponse200ItemData | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = MapOrderProductsResponse200ItemData.from_dict(_data)




        status_code = d.pop("status_code", UNSET)

        success = d.pop("success", UNSET)

        message = d.pop("message", UNSET)

        map_order_products_response_200_item = cls(
            data=data,
            status_code=status_code,
            success=success,
            message=message,
        )


        map_order_products_response_200_item.additional_properties = d
        return map_order_products_response_200_item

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
