from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GenerateInternationalManifestBody")



@_attrs_define
class GenerateInternationalManifestBody:
    """ 
        Attributes:
            shipment_id (list[int]): The shipment id(s) to generate the manifest for, as an array (a single id is also
                accepted). Return and hyperlocal shipments cannot be manifested.
            ids (list[int] | Unset): Shipment IDs to include in the manifest. Not validated — non-numeric or foreign-company
                IDs are simply filtered out by the company-scoped query.
            pdf_format (str | Unset): Only the literal value "new" selects the new layout; any other value falls back to the
                legacy layout. Not validated against an allow-list. Default: 'new'.
     """

    shipment_id: list[int]
    ids: list[int] | Unset = UNSET
    pdf_format: str | Unset = 'new'
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id



        ids: list[int] | Unset = UNSET
        if not isinstance(self.ids, Unset):
            ids = self.ids



        pdf_format = self.pdf_format


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "shipment_id": shipment_id,
        })
        if ids is not UNSET:
            field_dict["ids"] = ids
        if pdf_format is not UNSET:
            field_dict["pdf_format"] = pdf_format

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipment_id = cast(list[int], d.pop("shipment_id"))


        ids = cast(list[int], d.pop("ids", UNSET))


        pdf_format = d.pop("pdf_format", UNSET)

        generate_international_manifest_body = cls(
            shipment_id=shipment_id,
            ids=ids,
            pdf_format=pdf_format,
        )


        generate_international_manifest_body.additional_properties = d
        return generate_international_manifest_body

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
