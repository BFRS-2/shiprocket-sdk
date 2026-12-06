from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.submit_international_kyc_body_documents_item import SubmitInternationalKycBodyDocumentsItem





T = TypeVar("T", bound="SubmitInternationalKycBody")



@_attrs_define
class SubmitInternationalKycBody:
    """ 
        Attributes:
            organization_type (str): Seller organization type (for example company). Required.
            ip_address (str): Seller's IP address (a valid IP address).
            documents (list[SubmitInternationalKycBodyDocumentsItem]): Documentation for the organization type (each
                document not greater than 3 MB). Required: at least one entry, each with a document_name and attachments as
                jpeg, jpg or pdf files.
     """

    organization_type: str
    ip_address: str
    documents: list[SubmitInternationalKycBodyDocumentsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.submit_international_kyc_body_documents_item import SubmitInternationalKycBodyDocumentsItem # noqa: PLC0415
        organization_type = self.organization_type

        ip_address = self.ip_address

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "organization_type": organization_type,
            "ip_address": ip_address,
            "documents": documents,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_international_kyc_body_documents_item import SubmitInternationalKycBodyDocumentsItem # noqa: PLC0415
        d = dict(src_dict)
        organization_type = d.pop("organization_type")

        ip_address = d.pop("ip_address")

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in (_documents):
            documents_item = SubmitInternationalKycBodyDocumentsItem.from_dict(documents_item_data)



            documents.append(documents_item)


        submit_international_kyc_body = cls(
            organization_type=organization_type,
            ip_address=ip_address,
            documents=documents,
        )


        submit_international_kyc_body.additional_properties = d
        return submit_international_kyc_body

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
