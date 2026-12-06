from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TrackAwbsResponse200TrackingData")



@_attrs_define
class TrackAwbsResponse200TrackingData:
    """ Only present at top level in the no-shipment fallback case.

        Attributes:
            track_status (int | Unset): 1 when tracking activities exist, 0 when none were found or the tracking lookup
                failed.
            error (str | Unset): Aahh! There is no shipment present against this tracking id.
     """

    track_status: int | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        track_status = self.track_status

        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if track_status is not UNSET:
            field_dict["track_status"] = track_status
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        track_status = d.pop("track_status", UNSET)

        error = d.pop("error", UNSET)

        track_awbs_response_200_tracking_data = cls(
            track_status=track_status,
            error=error,
        )


        track_awbs_response_200_tracking_data.additional_properties = d
        return track_awbs_response_200_tracking_data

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
