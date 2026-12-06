from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TrackingWebhookScan")



@_attrs_define
class TrackingWebhookScan:
    """ One courier scan. Couriers send different scan data, so treat every scan field as optional.

        Attributes:
            date (str | Unset): When the scan happened, as `YYYY-MM-DD HH:MM:SS`.
            status (str | Unset): The courier's own status code for the scan.
            activity (str | Unset): The courier's description of the scan.
            location (str | Unset): Where the scan happened.
            sr_status (int | str | Unset): Shiprocket shipment status ID the scan maps to, or `NA` when it maps to none.
            sr_status_label (str | Unset): Label for `sr-status`, or `NA`.
     """

    date: str | Unset = UNSET
    status: str | Unset = UNSET
    activity: str | Unset = UNSET
    location: str | Unset = UNSET
    sr_status: int | str | Unset = UNSET
    sr_status_label: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        date = self.date

        status = self.status

        activity = self.activity

        location = self.location

        sr_status: int | str | Unset
        if isinstance(self.sr_status, Unset):
            sr_status = UNSET
        else:
            sr_status = self.sr_status

        sr_status_label = self.sr_status_label


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if status is not UNSET:
            field_dict["status"] = status
        if activity is not UNSET:
            field_dict["activity"] = activity
        if location is not UNSET:
            field_dict["location"] = location
        if sr_status is not UNSET:
            field_dict["sr-status"] = sr_status
        if sr_status_label is not UNSET:
            field_dict["sr-status-label"] = sr_status_label

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date", UNSET)

        status = d.pop("status", UNSET)

        activity = d.pop("activity", UNSET)

        location = d.pop("location", UNSET)

        def _parse_sr_status(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        sr_status = _parse_sr_status(d.pop("sr-status", UNSET))


        sr_status_label = d.pop("sr-status-label", UNSET)

        tracking_webhook_scan = cls(
            date=date,
            status=status,
            activity=activity,
            location=location,
            sr_status=sr_status,
            sr_status_label=sr_status_label,
        )


        tracking_webhook_scan.additional_properties = d
        return tracking_webhook_scan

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
