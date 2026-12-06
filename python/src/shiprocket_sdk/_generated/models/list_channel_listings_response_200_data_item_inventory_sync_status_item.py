from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListChannelListingsResponse200DataItemInventorySyncStatusItem")



@_attrs_define
class ListChannelListingsResponse200DataItemInventorySyncStatusItem:
    """ 
        Attributes:
            warehouse (str | Unset):
            qty (str | Unset):
            status (bool | Unset):
            at (str | Unset):
            error (str | Unset):
     """

    warehouse: str | Unset = UNSET
    qty: str | Unset = UNSET
    status: bool | Unset = UNSET
    at: str | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        warehouse = self.warehouse

        qty = self.qty

        status = self.status

        at = self.at

        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if warehouse is not UNSET:
            field_dict["warehouse"] = warehouse
        if qty is not UNSET:
            field_dict["qty"] = qty
        if status is not UNSET:
            field_dict["status"] = status
        if at is not UNSET:
            field_dict["at"] = at
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        warehouse = d.pop("warehouse", UNSET)

        qty = d.pop("qty", UNSET)

        status = d.pop("status", UNSET)

        at = d.pop("at", UNSET)

        error = d.pop("error", UNSET)

        list_channel_listings_response_200_data_item_inventory_sync_status_item = cls(
            warehouse=warehouse,
            qty=qty,
            status=status,
            at=at,
            error=error,
        )


        list_channel_listings_response_200_data_item_inventory_sync_status_item.additional_properties = d
        return list_channel_listings_response_200_data_item_inventory_sync_status_item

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
