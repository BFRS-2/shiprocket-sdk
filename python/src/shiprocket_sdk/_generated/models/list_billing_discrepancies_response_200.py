from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_billing_discrepancies_response_200_data_item import ListBillingDiscrepanciesResponse200DataItem





T = TypeVar("T", bound="ListBillingDiscrepanciesResponse200")



@_attrs_define
class ListBillingDiscrepanciesResponse200:
    """ 
        Attributes:
            status (int | Unset): Always 200.
            data (list[ListBillingDiscrepanciesResponse200DataItem] | Unset): Discrepancy rows for the requested page; empty
                array when none.
            upper_fold_text (str | Unset): Fixed text: 'The entered weight for the below given shipment was incorrect.
                Please allow us to make deduction on the basis of correct charged weight as shared by the courier company.'
            lower_fild_text (str | Unset): Fixed text (key is misspelled in source): 'To raise a ticket for your queries,
                please call us on 011-39595108 or email us at support@shiprocket.in'
     """

    status: int | Unset = UNSET
    data: list[ListBillingDiscrepanciesResponse200DataItem] | Unset = UNSET
    upper_fold_text: str | Unset = UNSET
    lower_fild_text: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_billing_discrepancies_response_200_data_item import ListBillingDiscrepanciesResponse200DataItem # noqa: PLC0415
        status = self.status

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        upper_fold_text = self.upper_fold_text

        lower_fild_text = self.lower_fild_text


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if data is not UNSET:
            field_dict["data"] = data
        if upper_fold_text is not UNSET:
            field_dict["upper_fold_text"] = upper_fold_text
        if lower_fild_text is not UNSET:
            field_dict["lower_fild_text"] = lower_fild_text

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_billing_discrepancies_response_200_data_item import ListBillingDiscrepanciesResponse200DataItem # noqa: PLC0415
        d = dict(src_dict)
        status = d.pop("status", UNSET)

        _data = d.pop("data", UNSET)
        data: list[ListBillingDiscrepanciesResponse200DataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = ListBillingDiscrepanciesResponse200DataItem.from_dict(data_item_data)



                data.append(data_item)


        upper_fold_text = d.pop("upper_fold_text", UNSET)

        lower_fild_text = d.pop("lower_fild_text", UNSET)

        list_billing_discrepancies_response_200 = cls(
            status=status,
            data=data,
            upper_fold_text=upper_fold_text,
            lower_fild_text=lower_fild_text,
        )


        list_billing_discrepancies_response_200.additional_properties = d
        return list_billing_discrepancies_response_200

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
