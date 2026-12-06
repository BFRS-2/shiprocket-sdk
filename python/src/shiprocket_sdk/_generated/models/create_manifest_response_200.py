from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_manifest_response_200_status import check_create_manifest_response_200_status
from ..models.create_manifest_response_200_status import CreateManifestResponse200Status
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateManifestResponse200")



@_attrs_define
class CreateManifestResponse200:
    """ 
        Attributes:
            status (CreateManifestResponse200Status | Unset): 1 when a manifest URL was produced without errors, 0
                otherwise.
            manifest_url (str | Unset):
            error (list[str] | Unset): Error messages for shipments/manifests that could not be generated; empty on success.
            message (str | Unset): Present only on pre-validation failure: 'Manifest cannot be generated for Reverse
                Shipment', 'Please remove the following hyperlocal shipments to generate manifest', or 'Manifest not generated'.
            check_ids (list[int] | Unset): Present only on pre-validation failure: shipment IDs that caused the rejection.
     """

    status: CreateManifestResponse200Status | Unset = UNSET
    manifest_url: str | Unset = UNSET
    error: list[str] | Unset = UNSET
    message: str | Unset = UNSET
    check_ids: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: int | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        manifest_url = self.manifest_url

        error: list[str] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error



        message = self.message

        check_ids: list[int] | Unset = UNSET
        if not isinstance(self.check_ids, Unset):
            check_ids = self.check_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if manifest_url is not UNSET:
            field_dict["manifest_url"] = manifest_url
        if error is not UNSET:
            field_dict["error"] = error
        if message is not UNSET:
            field_dict["message"] = message
        if check_ids is not UNSET:
            field_dict["check_ids"] = check_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: CreateManifestResponse200Status | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_create_manifest_response_200_status(_status)




        manifest_url = d.pop("manifest_url", UNSET)

        error = cast(list[str], d.pop("error", UNSET))


        message = d.pop("message", UNSET)

        check_ids = cast(list[int], d.pop("check_ids", UNSET))


        create_manifest_response_200 = cls(
            status=status,
            manifest_url=manifest_url,
            error=error,
            message=message,
            check_ids=check_ids,
        )


        create_manifest_response_200.additional_properties = d
        return create_manifest_response_200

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
