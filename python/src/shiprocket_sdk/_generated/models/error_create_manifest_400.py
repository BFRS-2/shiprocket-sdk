from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ErrorCreateManifest400")



@_attrs_define
class ErrorCreateManifest400:
    """ 
        Attributes:
            message (str | Unset): 'Manifest already generated.' for a single shipment or 'Manifest already generated for
                some shipments' for bulk.
            status_code (int | Unset): Always 400.
            already_manifested_shipment_ids (list[int] | Unset): Requested shipment IDs that already belong to an active
                manifest (only present for the already-manifested case).
     """

    message: str | Unset = UNSET
    status_code: int | Unset = UNSET
    already_manifested_shipment_ids: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message = self.message

        status_code = self.status_code

        already_manifested_shipment_ids: list[int] | Unset = UNSET
        if not isinstance(self.already_manifested_shipment_ids, Unset):
            already_manifested_shipment_ids = self.already_manifested_shipment_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message is not UNSET:
            field_dict["message"] = message
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if already_manifested_shipment_ids is not UNSET:
            field_dict["already_manifested_shipment_ids"] = already_manifested_shipment_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        status_code = d.pop("status_code", UNSET)

        already_manifested_shipment_ids = cast(list[int], d.pop("already_manifested_shipment_ids", UNSET))


        error_create_manifest_400 = cls(
            message=message,
            status_code=status_code,
            already_manifested_shipment_ids=already_manifested_shipment_ids,
        )


        error_create_manifest_400.additional_properties = d
        return error_create_manifest_400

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
