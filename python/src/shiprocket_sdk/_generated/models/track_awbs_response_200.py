from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_awbs_response_200_additional_property import TrackAwbsResponse200AdditionalProperty
  from ..models.track_awbs_response_200_tracking_data import TrackAwbsResponse200TrackingData





T = TypeVar("T", bound="TrackAwbsResponse200")



@_attrs_define
class TrackAwbsResponse200:
    """ An object keyed by the AWBs that resolved, each value a `tracking_data` block. When none resolve the body is a
    single `tracking_data` with `track_status: 0` and an `error` message instead.

        Attributes:
            tracking_data (TrackAwbsResponse200TrackingData | Unset): Only present at top level in the no-shipment fallback
                case.
     """

    tracking_data: TrackAwbsResponse200TrackingData | Unset = UNSET
    additional_properties: dict[str, TrackAwbsResponse200AdditionalProperty] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_awbs_response_200_additional_property import TrackAwbsResponse200AdditionalProperty # noqa: PLC0415
        from ..models.track_awbs_response_200_tracking_data import TrackAwbsResponse200TrackingData # noqa: PLC0415
        tracking_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tracking_data, Unset):
            tracking_data = self.tracking_data.to_dict()


        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        field_dict.update({
        })
        if tracking_data is not UNSET:
            field_dict["tracking_data"] = tracking_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.track_awbs_response_200_additional_property import TrackAwbsResponse200AdditionalProperty # noqa: PLC0415
        from ..models.track_awbs_response_200_tracking_data import TrackAwbsResponse200TrackingData # noqa: PLC0415
        d = dict(src_dict)
        _tracking_data = d.pop("tracking_data", UNSET)
        tracking_data: TrackAwbsResponse200TrackingData | Unset
        if isinstance(_tracking_data,  Unset):
            tracking_data = UNSET
        else:
            tracking_data = TrackAwbsResponse200TrackingData.from_dict(_tracking_data)




        track_awbs_response_200 = cls(
            tracking_data=tracking_data,
        )


        from ..models.track_awbs_response_200_additional_property_tracking_data import TrackAwbsResponse200AdditionalPropertyTrackingData # noqa: PLC0415
        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = TrackAwbsResponse200AdditionalProperty.from_dict(prop_dict)



            additional_properties[prop_name] = additional_property

        track_awbs_response_200.additional_properties = additional_properties
        return track_awbs_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> TrackAwbsResponse200AdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: TrackAwbsResponse200AdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
