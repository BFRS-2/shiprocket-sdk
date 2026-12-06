from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_return_orders_response_200_data_item_qc_settings_item_qc_values import ListReturnOrdersResponse200DataItemQcSettingsItemQcValues





T = TypeVar("T", bound="ListReturnOrdersResponse200DataItemQcSettingsItem")



@_attrs_define
class ListReturnOrdersResponse200DataItemQcSettingsItem:
    """ 
        Attributes:
            product_id (int | Unset):
            qc_values (ListReturnOrdersResponse200DataItemQcSettingsItemQcValues | Unset):
     """

    product_id: int | Unset = UNSET
    qc_values: ListReturnOrdersResponse200DataItemQcSettingsItemQcValues | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_return_orders_response_200_data_item_qc_settings_item_qc_values import ListReturnOrdersResponse200DataItemQcSettingsItemQcValues # noqa: PLC0415
        product_id = self.product_id

        qc_values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_values, Unset):
            qc_values = self.qc_values.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if qc_values is not UNSET:
            field_dict["qc_values"] = qc_values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_return_orders_response_200_data_item_qc_settings_item_qc_values import ListReturnOrdersResponse200DataItemQcSettingsItemQcValues # noqa: PLC0415
        d = dict(src_dict)
        product_id = d.pop("product_id", UNSET)

        _qc_values = d.pop("qc_values", UNSET)
        qc_values: ListReturnOrdersResponse200DataItemQcSettingsItemQcValues | Unset
        if isinstance(_qc_values,  Unset):
            qc_values = UNSET
        else:
            qc_values = ListReturnOrdersResponse200DataItemQcSettingsItemQcValues.from_dict(_qc_values)




        list_return_orders_response_200_data_item_qc_settings_item = cls(
            product_id=product_id,
            qc_values=qc_values,
        )


        list_return_orders_response_200_data_item_qc_settings_item.additional_properties = d
        return list_return_orders_response_200_data_item_qc_settings_item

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
