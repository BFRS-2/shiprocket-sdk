from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GenerateLabelInvoiceResponse200")



@_attrs_define
class GenerateLabelInvoiceResponse200:
    """ 
        Attributes:
            completed (bool): Always true: the label is generated within the request.
            file_url (str): URL of the combined label+invoice PDF; empty string when generation failed.
            error_file_url (str): URL of the error report file; empty string when none.
            success_count (int): Number of shipments whose label+invoice were generated.
            error_count (int): Number of shipments that failed; equals the unique input count when the whole run failed.
     """

    completed: bool
    file_url: str
    error_file_url: str
    success_count: int
    error_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        completed = self.completed

        file_url = self.file_url

        error_file_url = self.error_file_url

        success_count = self.success_count

        error_count = self.error_count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "completed": completed,
            "file_url": file_url,
            "error_file_url": error_file_url,
            "success_count": success_count,
            "error_count": error_count,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        completed = d.pop("completed")

        file_url = d.pop("file_url")

        error_file_url = d.pop("error_file_url")

        success_count = d.pop("success_count")

        error_count = d.pop("error_count")

        generate_label_invoice_response_200 = cls(
            completed=completed,
            file_url=file_url,
            error_file_url=error_file_url,
            success_count=success_count,
            error_count=error_count,
        )


        generate_label_invoice_response_200.additional_properties = d
        return generate_label_invoice_response_200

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
