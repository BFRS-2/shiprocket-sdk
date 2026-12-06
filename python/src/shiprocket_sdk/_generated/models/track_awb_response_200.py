from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_awb_response_200_tracking_data import TrackAwbResponse200TrackingData





T = TypeVar("T", bound="TrackAwbResponse200")



@_attrs_define
class TrackAwbResponse200:
    """ 
        Attributes:
            tracking_data (TrackAwbResponse200TrackingData | Unset):
     """

    tracking_data: TrackAwbResponse200TrackingData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_awb_response_200_tracking_data import TrackAwbResponse200TrackingData # noqa: PLC0415
        tracking_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tracking_data, Unset):
            tracking_data = self.tracking_data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if tracking_data is not UNSET:
            field_dict["tracking_data"] = tracking_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.track_awb_response_200_tracking_data import TrackAwbResponse200TrackingData # noqa: PLC0415
        d = dict(src_dict)
        _tracking_data = d.pop("tracking_data", UNSET)
        tracking_data: TrackAwbResponse200TrackingData | Unset
        if isinstance(_tracking_data,  Unset):
            tracking_data = UNSET
        else:
            tracking_data = TrackAwbResponse200TrackingData.from_dict(_tracking_data)




        track_awb_response_200 = cls(
            tracking_data=tracking_data,
        )


        track_awb_response_200.additional_properties = d
        return track_awb_response_200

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
