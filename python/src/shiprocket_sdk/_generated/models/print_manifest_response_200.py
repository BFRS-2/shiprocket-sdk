from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PrintManifestResponse200")



@_attrs_define
class PrintManifestResponse200:
    """ 
        Attributes:
            manifest_url (str | Unset): URL of the generated manifest PDF; empty string when queued or nothing printable.
            message (str | Unset): Optional status message, e.g. 'Please wait while your manifests are being generated',
                'Manifest are being generated and will take around 5-10 mins. Once generated, manifest will be sent on your
                email.', 'No printable manifests....', or 'Some manifests are sent to email.'
     """

    manifest_url: str | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        manifest_url = self.manifest_url

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if manifest_url is not UNSET:
            field_dict["manifest_url"] = manifest_url
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        manifest_url = d.pop("manifest_url", UNSET)

        message = d.pop("message", UNSET)

        print_manifest_response_200 = cls(
            manifest_url=manifest_url,
            message=message,
        )


        print_manifest_response_200.additional_properties = d
        return print_manifest_response_200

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
