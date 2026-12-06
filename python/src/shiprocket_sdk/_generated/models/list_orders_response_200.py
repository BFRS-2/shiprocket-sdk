from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_orders_response_200_data_item import ListOrdersResponse200DataItem
  from ..models.list_orders_response_200_meta import ListOrdersResponse200Meta
  from ..models.list_orders_response_200_permissions import ListOrdersResponse200Permissions





T = TypeVar("T", bound="ListOrdersResponse200")



@_attrs_define
class ListOrdersResponse200:
    """ 
        Attributes:
            data (list[ListOrdersResponse200DataItem] | Unset):
            meta (ListOrdersResponse200Meta | Unset):
            success (bool | Unset): Only present on guard-rail responses such as invalid `updated_from`/`updated_to`
                combinations.
            error (str | Unset): Human-readable error message on guard-rail responses (e.g. "Please send update_from date
                along with update_to date.").
            count (int | Unset): Only when `get_count=1`: number of orders matching the filters (the body is then `count`,
                `es_on`, `permissions` only).
            es_on (Any | Unset): Only when `get_count=1`.
            permissions (ListOrdersResponse200Permissions | Unset): Only when `get_count=1`.
     """

    data: list[ListOrdersResponse200DataItem] | Unset = UNSET
    meta: ListOrdersResponse200Meta | Unset = UNSET
    success: bool | Unset = UNSET
    error: str | Unset = UNSET
    count: int | Unset = UNSET
    es_on: Any | Unset = UNSET
    permissions: ListOrdersResponse200Permissions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_orders_response_200_data_item import ListOrdersResponse200DataItem # noqa: PLC0415
        from ..models.list_orders_response_200_meta import ListOrdersResponse200Meta # noqa: PLC0415
        from ..models.list_orders_response_200_permissions import ListOrdersResponse200Permissions # noqa: PLC0415
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()

        success = self.success

        error = self.error

        count = self.count

        es_on = self.es_on

        permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if meta is not UNSET:
            field_dict["meta"] = meta
        if success is not UNSET:
            field_dict["success"] = success
        if error is not UNSET:
            field_dict["error"] = error
        if count is not UNSET:
            field_dict["count"] = count
        if es_on is not UNSET:
            field_dict["es_on"] = es_on
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_orders_response_200_data_item import ListOrdersResponse200DataItem # noqa: PLC0415
        from ..models.list_orders_response_200_meta import ListOrdersResponse200Meta # noqa: PLC0415
        from ..models.list_orders_response_200_permissions import ListOrdersResponse200Permissions # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[ListOrdersResponse200DataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = ListOrdersResponse200DataItem.from_dict(data_item_data)



                data.append(data_item)


        _meta = d.pop("meta", UNSET)
        meta: ListOrdersResponse200Meta | Unset
        if isinstance(_meta,  Unset):
            meta = UNSET
        else:
            meta = ListOrdersResponse200Meta.from_dict(_meta)




        success = d.pop("success", UNSET)

        error = d.pop("error", UNSET)

        count = d.pop("count", UNSET)

        es_on = d.pop("es_on", UNSET)

        _permissions = d.pop("permissions", UNSET)
        permissions: ListOrdersResponse200Permissions | Unset
        if isinstance(_permissions,  Unset):
            permissions = UNSET
        else:
            permissions = ListOrdersResponse200Permissions.from_dict(_permissions)




        list_orders_response_200 = cls(
            data=data,
            meta=meta,
            success=success,
            error=error,
            count=count,
            es_on=es_on,
            permissions=permissions,
        )


        list_orders_response_200.additional_properties = d
        return list_orders_response_200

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
