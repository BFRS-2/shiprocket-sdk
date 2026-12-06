from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ImportOrdersResponse200")



@_attrs_define
class ImportOrdersResponse200:
    """ 
        Attributes:
            id (int | Unset): Identifier of the created Import record.
            file_name (str | Unset): Stored file name (spaces replaced with underscores; hashed for domestic/return non-B2B
                uploads).
            message (str | Unset): Present when mandatory header columns are missing.
            missing_columns (list[str] | Unset): Present only when the CSV header row lacks mandatory bulk-upload columns.
            error_file (bool | Unset): Present only on header rejection; true when a downloadable error CSV was generated.
     """

    id: int | Unset = UNSET
    file_name: str | Unset = UNSET
    message: str | Unset = UNSET
    missing_columns: list[str] | Unset = UNSET
    error_file: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        file_name = self.file_name

        message = self.message

        missing_columns: list[str] | Unset = UNSET
        if not isinstance(self.missing_columns, Unset):
            missing_columns = self.missing_columns



        error_file = self.error_file


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if file_name is not UNSET:
            field_dict["file_name"] = file_name
        if message is not UNSET:
            field_dict["message"] = message
        if missing_columns is not UNSET:
            field_dict["missing_columns"] = missing_columns
        if error_file is not UNSET:
            field_dict["error_file"] = error_file

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        file_name = d.pop("file_name", UNSET)

        message = d.pop("message", UNSET)

        missing_columns = cast(list[str], d.pop("missing_columns", UNSET))


        error_file = d.pop("error_file", UNSET)

        import_orders_response_200 = cls(
            id=id,
            file_name=file_name,
            message=message,
            missing_columns=missing_columns,
            error_file=error_file,
        )


        import_orders_response_200.additional_properties = d
        return import_orders_response_200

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
