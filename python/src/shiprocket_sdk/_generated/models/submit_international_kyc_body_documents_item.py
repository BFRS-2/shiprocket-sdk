from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.submit_international_kyc_body_documents_item_attachment_item import SubmitInternationalKycBodyDocumentsItemAttachmentItem





T = TypeVar("T", bound="SubmitInternationalKycBodyDocumentsItem")



@_attrs_define
class SubmitInternationalKycBodyDocumentsItem:
    """ 
        Attributes:
            document_name (str): Document label; required (message: 'Please check the documentation and provide valid
                document_name.'). Names are not checked against a list here; the international KYC service decides.
            attachment (list[SubmitInternationalKycBodyDocumentsItemAttachmentItem] | Unset): File attachments for this
                document. Not required here: a document with no `attachment` key passes validation and is forwarded to the
                international KYC service unchanged. No per-file size check is applied here.
            document_value (str | Unset): Optional identifier value for the document (e.g. the document number). Forwarded
                as-is to the KYC service; not checked here.
     """

    document_name: str
    attachment: list[SubmitInternationalKycBodyDocumentsItemAttachmentItem] | Unset = UNSET
    document_value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.submit_international_kyc_body_documents_item_attachment_item import SubmitInternationalKycBodyDocumentsItemAttachmentItem # noqa: PLC0415
        document_name = self.document_name

        attachment: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = []
            for attachment_item_data in self.attachment:
                attachment_item = attachment_item_data.to_dict()
                attachment.append(attachment_item)



        document_value = self.document_value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "document_name": document_name,
        })
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if document_value is not UNSET:
            field_dict["document_value"] = document_value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_international_kyc_body_documents_item_attachment_item import SubmitInternationalKycBodyDocumentsItemAttachmentItem # noqa: PLC0415
        d = dict(src_dict)
        document_name = d.pop("document_name")

        _attachment = d.pop("attachment", UNSET)
        attachment: list[SubmitInternationalKycBodyDocumentsItemAttachmentItem] | Unset = UNSET
        if _attachment is not UNSET:
            attachment = []
            for attachment_item_data in _attachment:
                attachment_item = SubmitInternationalKycBodyDocumentsItemAttachmentItem.from_dict(attachment_item_data)



                attachment.append(attachment_item)


        document_value = d.pop("document_value", UNSET)

        submit_international_kyc_body_documents_item = cls(
            document_name=document_name,
            attachment=attachment,
            document_value=document_value,
        )


        submit_international_kyc_body_documents_item.additional_properties = d
        return submit_international_kyc_body_documents_item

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
