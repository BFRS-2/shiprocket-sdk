from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AssignInternationalAwbResponse200ResponseDataAssignedDateTime")



@_attrs_define
class AssignInternationalAwbResponse200ResponseDataAssignedDateTime:
    """ 
        Attributes:
            date (str | Unset): Assignment timestamp.
            timezone_type (int | Unset): How the timezone of this timestamp is represented; 3 means a named timezone such as
                Asia/Kolkata.
            timezone (str | Unset): Timezone name, e.g. Asia/Kolkata.
     """

    date: str | Unset = UNSET
    timezone_type: int | Unset = UNSET
    timezone: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        date = self.date

        timezone_type = self.timezone_type

        timezone = self.timezone


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if timezone_type is not UNSET:
            field_dict["timezone_type"] = timezone_type
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date", UNSET)

        timezone_type = d.pop("timezone_type", UNSET)

        timezone = d.pop("timezone", UNSET)

        assign_international_awb_response_200_response_data_assigned_date_time = cls(
            date=date,
            timezone_type=timezone_type,
            timezone=timezone,
        )


        assign_international_awb_response_200_response_data_assigned_date_time.additional_properties = d
        return assign_international_awb_response_200_response_data_assigned_date_time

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
