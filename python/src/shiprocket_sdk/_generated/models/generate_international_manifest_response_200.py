from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GenerateInternationalManifestResponse200")



@_attrs_define
class GenerateInternationalManifestResponse200:
    """ 
        Attributes:
            status (int | Unset): 1 when a manifest URL was produced, 0 when generation/download failed or when no eligible
                shipment IDs remained. Absent entirely in the reverse-shipment and ineligible-status rejection payloads.
            manifest_url (str | Unset): Empty string when generation failed. Absent in the rejection payloads.
            message (str | Unset): Present instead of the manifest payload when the request is rejected: "Manifest cannot be
                generated for Reverse Shipment", "Please remove the following hyperlocal shipments to generate manifest", or
                "Manifest not generated".
            check_ids (list[int] | Unset): Shipment IDs that caused the rejection (reverse, hyperlocal, or not in an
                eligible pickup status).
            error (list[str] | Unset): Per-manifest error messages collected while creating or re-downloading manifests;
                empty when status is 1. Absent in the rejection payloads.
     """

    status: int | Unset = UNSET
    manifest_url: str | Unset = UNSET
    message: str | Unset = UNSET
    check_ids: list[int] | Unset = UNSET
    error: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        manifest_url = self.manifest_url

        message = self.message

        check_ids: list[int] | Unset = UNSET
        if not isinstance(self.check_ids, Unset):
            check_ids = self.check_ids



        error: list[str] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if manifest_url is not UNSET:
            field_dict["manifest_url"] = manifest_url
        if message is not UNSET:
            field_dict["message"] = message
        if check_ids is not UNSET:
            field_dict["check_ids"] = check_ids
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status", UNSET)

        manifest_url = d.pop("manifest_url", UNSET)

        message = d.pop("message", UNSET)

        check_ids = cast(list[int], d.pop("check_ids", UNSET))


        error = cast(list[str], d.pop("error", UNSET))


        generate_international_manifest_response_200 = cls(
            status=status,
            manifest_url=manifest_url,
            message=message,
            check_ids=check_ids,
            error=error,
        )


        generate_international_manifest_response_200.additional_properties = d
        return generate_international_manifest_response_200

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
