from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo")



@_attrs_define
class TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo:
    """ Present only for mobile-number lookups.

        Attributes:
            mobile (str | Unset):
            email (str | Unset):
     """

    mobile: str | Unset = UNSET
    email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        mobile = self.mobile

        email = self.email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if mobile is not UNSET:
            field_dict["mobile"] = mobile
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mobile = d.pop("mobile", UNSET)

        email = d.pop("email", UNSET)

        track_awbs_response_200_additional_property_tracking_data_customer_info = cls(
            mobile=mobile,
            email=email,
        )


        track_awbs_response_200_additional_property_tracking_data_customer_info.additional_properties = d
        return track_awbs_response_200_additional_property_tracking_data_customer_info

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
