from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderOrderInsurance")



@_attrs_define
class OrderOrderInsurance:
    """ 
        Attributes:
            insurance_status (str | Unset):
            policy_no (str | Unset):
            claim_enable (bool | Unset):
     """

    insurance_status: str | Unset = UNSET
    policy_no: str | Unset = UNSET
    claim_enable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        insurance_status = self.insurance_status

        policy_no = self.policy_no

        claim_enable = self.claim_enable


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if insurance_status is not UNSET:
            field_dict["insurance_status"] = insurance_status
        if policy_no is not UNSET:
            field_dict["policy_no"] = policy_no
        if claim_enable is not UNSET:
            field_dict["claim_enable"] = claim_enable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        insurance_status = d.pop("insurance_status", UNSET)

        policy_no = d.pop("policy_no", UNSET)

        claim_enable = d.pop("claim_enable", UNSET)

        order_order_insurance = cls(
            insurance_status=insurance_status,
            policy_no=policy_no,
            claim_enable=claim_enable,
        )


        order_order_insurance.additional_properties = d
        return order_order_insurance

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
