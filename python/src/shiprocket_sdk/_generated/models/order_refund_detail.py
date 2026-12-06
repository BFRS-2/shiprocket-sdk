from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OrderRefundDetail")



@_attrs_define
class OrderRefundDetail:
    """ 
        Attributes:
            refund_mode (str | Unset):
            account_holder_name (str | Unset):
            account_number (str | Unset):
            bank_ifsc (str | Unset):
            bank_name (str | Unset):
     """

    refund_mode: str | Unset = UNSET
    account_holder_name: str | Unset = UNSET
    account_number: str | Unset = UNSET
    bank_ifsc: str | Unset = UNSET
    bank_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        refund_mode = self.refund_mode

        account_holder_name = self.account_holder_name

        account_number = self.account_number

        bank_ifsc = self.bank_ifsc

        bank_name = self.bank_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if refund_mode is not UNSET:
            field_dict["refund_mode"] = refund_mode
        if account_holder_name is not UNSET:
            field_dict["account_holder_name"] = account_holder_name
        if account_number is not UNSET:
            field_dict["account_number"] = account_number
        if bank_ifsc is not UNSET:
            field_dict["bank_ifsc"] = bank_ifsc
        if bank_name is not UNSET:
            field_dict["bank_name"] = bank_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        refund_mode = d.pop("refund_mode", UNSET)

        account_holder_name = d.pop("account_holder_name", UNSET)

        account_number = d.pop("account_number", UNSET)

        bank_ifsc = d.pop("bank_ifsc", UNSET)

        bank_name = d.pop("bank_name", UNSET)

        order_refund_detail = cls(
            refund_mode=refund_mode,
            account_holder_name=account_holder_name,
            account_number=account_number,
            bank_ifsc=bank_ifsc,
            bank_name=bank_name,
        )


        order_refund_detail.additional_properties = d
        return order_refund_detail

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
