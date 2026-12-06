from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.print_manifest_body_pdf_format import check_print_manifest_body_pdf_format
from ..models.print_manifest_body_pdf_format import PrintManifestBodyPdfFormat
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PrintManifestBody")



@_attrs_define
class PrintManifestBody:
    """ 
        Attributes:
            order_ids (list[str]): The Shiprocket order ids whose manifest is to be printed, as an array (422 otherwise).
                Multiple ids can be passed together.
            ids (list[str] | Unset): Manifest ids to print. A single-element nested array is flattened. A manifest that
                already has a PDF is returned at once; only one without a PDF is built now (under 100 items) or in the
                background and emailed (100 or more). For several ids, existing PDFs are merged into one file.
            pdf_format (PrintManifestBodyPdfFormat | Unset): Manifest PDF layout; any value other than 'old' (case-
                insensitive) uses the new format. Default: 'new'.
     """

    order_ids: list[str]
    ids: list[str] | Unset = UNSET
    pdf_format: PrintManifestBodyPdfFormat | Unset = 'new'
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_ids = self.order_ids



        ids: list[str] | Unset = UNSET
        if not isinstance(self.ids, Unset):
            ids = self.ids



        pdf_format: str | Unset = UNSET
        if not isinstance(self.pdf_format, Unset):
            pdf_format = self.pdf_format



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_ids": order_ids,
        })
        if ids is not UNSET:
            field_dict["ids"] = ids
        if pdf_format is not UNSET:
            field_dict["pdf_format"] = pdf_format

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_ids = cast(list[str], d.pop("order_ids"))


        ids = cast(list[str], d.pop("ids", UNSET))


        _pdf_format = d.pop("pdf_format", UNSET)
        pdf_format: PrintManifestBodyPdfFormat | Unset
        if isinstance(_pdf_format,  Unset):
            pdf_format = UNSET
        else:
            pdf_format = check_print_manifest_body_pdf_format(_pdf_format)




        print_manifest_body = cls(
            order_ids=order_ids,
            ids=ids,
            pdf_format=pdf_format,
        )


        print_manifest_body.additional_properties = d
        return print_manifest_body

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
