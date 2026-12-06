from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_order_response_200_meta import GetOrderResponse200Meta
  from ..models.order import Order





T = TypeVar("T", bound="GetOrderResponse200")



@_attrs_define
class GetOrderResponse200:
    """ 
        Attributes:
            data (Order | Unset):
            meta (GetOrderResponse200Meta | Unset):
     """

    data: Order | Unset = UNSET
    meta: GetOrderResponse200Meta | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_order_response_200_meta import GetOrderResponse200Meta # noqa: PLC0415
        from ..models.order import Order # noqa: PLC0415
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_order_response_200_meta import GetOrderResponse200Meta # noqa: PLC0415
        from ..models.order import Order # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: Order | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = Order.from_dict(_data)




        _meta = d.pop("meta", UNSET)
        meta: GetOrderResponse200Meta | Unset
        if isinstance(_meta,  Unset):
            meta = UNSET
        else:
            meta = GetOrderResponse200Meta.from_dict(_meta)




        get_order_response_200 = cls(
            data=data,
            meta=meta,
        )


        get_order_response_200.additional_properties = d
        return get_order_response_200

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
