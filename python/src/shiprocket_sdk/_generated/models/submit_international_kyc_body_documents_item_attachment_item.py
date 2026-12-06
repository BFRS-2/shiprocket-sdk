from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.submit_international_kyc_body_documents_item_attachment_item_extension import check_submit_international_kyc_body_documents_item_attachment_item_extension
from ..models.submit_international_kyc_body_documents_item_attachment_item_extension import SubmitInternationalKycBodyDocumentsItemAttachmentItemExtension
from typing import cast






T = TypeVar("T", bound="SubmitInternationalKycBodyDocumentsItemAttachmentItem")



@_attrs_define
class SubmitInternationalKycBodyDocumentsItemAttachmentItem:
    """ 
        Attributes:
            file (str): Base64-encoded document contents. Required for every attachment entry you send (message: 'Please
                provide document file in base64 format for pdf'). Passed through as sent to the international KYC service.
            extension (SubmitInternationalKycBodyDocumentsItemAttachmentItemExtension): File extension.
     """

    file: str
    extension: SubmitInternationalKycBodyDocumentsItemAttachmentItemExtension
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        file = self.file

        extension: str = self.extension


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "file": file,
            "extension": extension,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = d.pop("file")

        extension = check_submit_international_kyc_body_documents_item_attachment_item_extension(d.pop("extension"))




        submit_international_kyc_body_documents_item_attachment_item = cls(
            file=file,
            extension=extension,
        )


        submit_international_kyc_body_documents_item_attachment_item.additional_properties = d
        return submit_international_kyc_body_documents_item_attachment_item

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
