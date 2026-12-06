from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_order_response_200_meta_hyperlocal_details import GetOrderResponse200MetaHyperlocalDetails
  from ..models.get_order_response_200_meta_marine_details import GetOrderResponse200MetaMarineDetails





T = TypeVar("T", bound="GetOrderResponse200Meta")



@_attrs_define
class GetOrderResponse200Meta:
    """ 
        Attributes:
            hyperlocal_details (GetOrderResponse200MetaHyperlocalDetails | Unset): Populated only for hyperlocal orders;
                otherwise an empty array.
            marine_details (GetOrderResponse200MetaMarineDetails | Unset): International marine shipment details; null
                otherwise.
     """

    hyperlocal_details: GetOrderResponse200MetaHyperlocalDetails | Unset = UNSET
    marine_details: GetOrderResponse200MetaMarineDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_order_response_200_meta_hyperlocal_details import GetOrderResponse200MetaHyperlocalDetails # noqa: PLC0415
        from ..models.get_order_response_200_meta_marine_details import GetOrderResponse200MetaMarineDetails # noqa: PLC0415
        hyperlocal_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hyperlocal_details, Unset):
            hyperlocal_details = self.hyperlocal_details.to_dict()

        marine_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.marine_details, Unset):
            marine_details = self.marine_details.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if hyperlocal_details is not UNSET:
            field_dict["hyperlocal_details"] = hyperlocal_details
        if marine_details is not UNSET:
            field_dict["marine_details"] = marine_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_order_response_200_meta_hyperlocal_details import GetOrderResponse200MetaHyperlocalDetails # noqa: PLC0415
        from ..models.get_order_response_200_meta_marine_details import GetOrderResponse200MetaMarineDetails # noqa: PLC0415
        d = dict(src_dict)
        _hyperlocal_details = d.pop("hyperlocal_details", UNSET)
        hyperlocal_details: GetOrderResponse200MetaHyperlocalDetails | Unset
        if isinstance(_hyperlocal_details,  Unset):
            hyperlocal_details = UNSET
        else:
            hyperlocal_details = GetOrderResponse200MetaHyperlocalDetails.from_dict(_hyperlocal_details)




        _marine_details = d.pop("marine_details", UNSET)
        marine_details: GetOrderResponse200MetaMarineDetails | Unset
        if isinstance(_marine_details,  Unset):
            marine_details = UNSET
        else:
            marine_details = GetOrderResponse200MetaMarineDetails.from_dict(_marine_details)




        get_order_response_200_meta = cls(
            hyperlocal_details=hyperlocal_details,
            marine_details=marine_details,
        )


        get_order_response_200_meta.additional_properties = d
        return get_order_response_200_meta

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
