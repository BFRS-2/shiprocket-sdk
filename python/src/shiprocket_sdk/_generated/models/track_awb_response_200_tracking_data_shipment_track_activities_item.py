from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem")



@_attrs_define
class TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem:
    """ 
        Attributes:
            date (None | str | Unset):
            status (str | Unset):
            activity (str | Unset):
            location (str | Unset):
            sr_status (str | Unset): Shipment status ID the scan maps to, or `NA` when it maps to none. See [Tracking
                statuses](/guides/tracking-statuses/).
            sr_status_label (str | Unset): Label for `sr-status` (the same labels as the webhook `shipment_status`), or
                `NA`. May be absent on older scans from some couriers.
            id (int | Unset): Legacy shipment_track path only.
            ship_track_id (int | Unset): Legacy shipment_track path only.
            latitude (str | Unset): Latitude the scan was recorded at, when the courier shares it. Returned by the tracking
                service; absent or empty when the courier has not supplied the data.
            longitude (str | Unset): Longitude the scan was recorded at, when the courier shares it. Returned by the
                tracking service; absent or empty when the courier has not supplied the data.
     """

    date: None | str | Unset = UNSET
    status: str | Unset = UNSET
    activity: str | Unset = UNSET
    location: str | Unset = UNSET
    sr_status: str | Unset = UNSET
    sr_status_label: str | Unset = UNSET
    id: int | Unset = UNSET
    ship_track_id: int | Unset = UNSET
    latitude: str | Unset = UNSET
    longitude: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        else:
            date = self.date

        status = self.status

        activity = self.activity

        location = self.location

        sr_status = self.sr_status

        sr_status_label = self.sr_status_label

        id = self.id

        ship_track_id = self.ship_track_id

        latitude = self.latitude

        longitude = self.longitude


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
        if id is not UNSET:
            field_dict["id"] = id
        if ship_track_id is not UNSET:
            field_dict["ship_track_id"] = ship_track_id
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date = _parse_date(d.pop("date", UNSET))


        status = d.pop("status", UNSET)

        activity = d.pop("activity", UNSET)

        location = d.pop("location", UNSET)

        sr_status = d.pop("sr-status", UNSET)

        sr_status_label = d.pop("sr-status-label", UNSET)

        id = d.pop("id", UNSET)

        ship_track_id = d.pop("ship_track_id", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        track_awb_response_200_tracking_data_shipment_track_activities_item = cls(
            date=date,
            status=status,
            activity=activity,
            location=location,
            sr_status=sr_status,
            sr_status_label=sr_status_label,
            id=id,
            ship_track_id=ship_track_id,
            latitude=latitude,
            longitude=longitude,
        )


        track_awb_response_200_tracking_data_shipment_track_activities_item.additional_properties = d
        return track_awb_response_200_tracking_data_shipment_track_activities_item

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
