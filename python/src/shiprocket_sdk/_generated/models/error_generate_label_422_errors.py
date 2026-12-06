from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ErrorGenerateLabel422Errors")



@_attrs_define
class ErrorGenerateLabel422Errors:
    """ 
        Attributes:
            shipment_id (list[str] | Unset):
     """

    shipment_id: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        shipment_id: list[str] | Unset = UNSET
        if not isinstance(self.shipment_id, Unset):
            shipment_id = self.shipment_id




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipment_id = cast(list[str], d.pop("shipment_id", UNSET))


        error_generate_label_422_errors = cls(
            shipment_id=shipment_id,
        )


        error_generate_label_422_errors.additional_properties = d
        return error_generate_label_422_errors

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
