from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.generate_label_body_label_template_id import check_generate_label_body_label_template_id
from ..models.generate_label_body_label_template_id import GenerateLabelBodyLabelTemplateId
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GenerateLabelBody")



@_attrs_define
class GenerateLabelBody:
    """ 
        Attributes:
            shipment_id (list[int]): The shipment id of the order whose label is to be generated. Multiple ids can be passed
                together as an array; it must be an array (422 otherwise). The AWB must already be assigned.
            label_template_id (GenerateLabelBodyLabelTemplateId | Unset): Label template to use (`in:1,2,3`).
            oid (int | str | Unset): A string value is matched against the channel order id only; a numeric value is matched
                against the channel order id or the Shiprocket order id. When oid resolves to a shipment it replaces any
                shipment_id you sent.
     """

    shipment_id: list[int]
    label_template_id: GenerateLabelBodyLabelTemplateId | Unset = UNSET
    oid: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id



        label_template_id: int | Unset = UNSET
        if not isinstance(self.label_template_id, Unset):
            label_template_id = self.label_template_id


        oid: int | str | Unset
        if isinstance(self.oid, Unset):
            oid = UNSET
        else:
            oid = self.oid


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "shipment_id": shipment_id,
        })
        if label_template_id is not UNSET:
            field_dict["label_template_id"] = label_template_id
        if oid is not UNSET:
            field_dict["oid"] = oid

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shipment_id = cast(list[int], d.pop("shipment_id"))


        _label_template_id = d.pop("label_template_id", UNSET)
        label_template_id: GenerateLabelBodyLabelTemplateId | Unset
        if isinstance(_label_template_id,  Unset):
            label_template_id = UNSET
        else:
            label_template_id = check_generate_label_body_label_template_id(_label_template_id)




        def _parse_oid(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        oid = _parse_oid(d.pop("oid", UNSET))


        generate_label_body = cls(
            shipment_id=shipment_id,
            label_template_id=label_template_id,
            oid=oid,
        )


        generate_label_body.additional_properties = d
        return generate_label_body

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
