from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.import_orders_body_type import check_import_orders_body_type
from ..models.import_orders_body_type import ImportOrdersBodyType
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import cast






T = TypeVar("T", bound="ImportOrdersBody")



@_attrs_define
class ImportOrdersBody:
    """ 
        Attributes:
            file (File): File to upload.
            type_ (ImportOrdersBodyType | Unset): Import operation. 'upload' creates orders and is the default when omitted;
                the row-limit, three-in-queue and mandatory-header checks apply only to this type. 'update' bulk-updates order
                information, 'update-awb-order' updates orders after AWB assignment, 'return-acknowledge' acknowledges return
                orders, 'bulk-cancel' cancels orders (max 1000 data rows; availability may depend on your account settings).
            domestic (bool | Unset): Set truthy for domestic bulk uploads; enables the Excel-based import path for xls/xlsx
                and the mandatory-header check for CSV. When empty with type=upload the import is recorded as
                bulk_upload_international.
     """

    file: File
    type_: ImportOrdersBodyType | Unset = UNSET
    domestic: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()


        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        domestic = self.domestic


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "file": file,
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if domestic is not UNSET:
            field_dict["domestic"] = domestic

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))



        if not isinstance(self.type_, Unset):
            files.append(("type", (None, str(self.type_).encode(), "text/plain")))



        if not isinstance(self.domestic, Unset):
            files.append(("domestic", (None, str(self.domestic).encode(), "text/plain")))




        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(
             payload = BytesIO(d.pop("file"))
        )




        _type_ = d.pop("type", UNSET)
        type_: ImportOrdersBodyType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_import_orders_body_type(_type_)




        domestic = d.pop("domestic", UNSET)

        import_orders_body = cls(
            file=file,
            type_=type_,
            domestic=domestic,
        )


        import_orders_body.additional_properties = d
        return import_orders_body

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
