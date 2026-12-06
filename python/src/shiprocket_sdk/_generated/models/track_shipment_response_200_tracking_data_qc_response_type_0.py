from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="TrackShipmentResponse200TrackingDataQcResponseType0")



@_attrs_define
class TrackShipmentResponse200TrackingDataQcResponseType0:
    """ QC image and failure reason saved with the order; an empty string when the shipment has no order.

        Attributes:
            qc_image (str | Unset):
            qc_failed_reason (str | Unset):
     """

    qc_image: str | Unset = UNSET
    qc_failed_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        qc_image = self.qc_image

        qc_failed_reason = self.qc_failed_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if qc_image is not UNSET:
            field_dict["qc_image"] = qc_image
        if qc_failed_reason is not UNSET:
            field_dict["qc_failed_reason"] = qc_failed_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        qc_image = d.pop("qc_image", UNSET)

        qc_failed_reason = d.pop("qc_failed_reason", UNSET)

        track_shipment_response_200_tracking_data_qc_response_type_0 = cls(
            qc_image=qc_image,
            qc_failed_reason=qc_failed_reason,
        )


        track_shipment_response_200_tracking_data_qc_response_type_0.additional_properties = d
        return track_shipment_response_200_tracking_data_qc_response_type_0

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
