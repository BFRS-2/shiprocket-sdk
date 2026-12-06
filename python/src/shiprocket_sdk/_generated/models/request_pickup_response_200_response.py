from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RequestPickupResponse200Response")



@_attrs_define
class RequestPickupResponse200Response:
    """ Courier-specific response payload.

        Attributes:
            data (Any | Unset): Courier message or queued-pickup marker (e.g. 'Pickup queued').
            pickup_scheduled_date (str | Unset): Pickup scheduled timestamp when provided by the courier.
            cutoff_time (Any | Unset): Pickup cutoff stamp computed from the pickup postcode and courier.
            pickup_token_number (str | Unset): Courier pickup reference.
            etd (Any | Unset): Estimated delivery, ONDC channels only.
     """

    data: Any | Unset = UNSET
    pickup_scheduled_date: str | Unset = UNSET
    cutoff_time: Any | Unset = UNSET
    pickup_token_number: str | Unset = UNSET
    etd: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        data = self.data

        pickup_scheduled_date = self.pickup_scheduled_date

        cutoff_time = self.cutoff_time

        pickup_token_number = self.pickup_token_number

        etd = self.etd


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if pickup_scheduled_date is not UNSET:
            field_dict["pickup_scheduled_date"] = pickup_scheduled_date
        if cutoff_time is not UNSET:
            field_dict["cutoff_time"] = cutoff_time
        if pickup_token_number is not UNSET:
            field_dict["pickup_token_number"] = pickup_token_number
        if etd is not UNSET:
            field_dict["etd"] = etd

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        data = d.pop("data", UNSET)

        pickup_scheduled_date = d.pop("pickup_scheduled_date", UNSET)

        cutoff_time = d.pop("cutoff_time", UNSET)

        pickup_token_number = d.pop("pickup_token_number", UNSET)

        etd = d.pop("etd", UNSET)

        request_pickup_response_200_response = cls(
            data=data,
            pickup_scheduled_date=pickup_scheduled_date,
            cutoff_time=cutoff_time,
            pickup_token_number=pickup_token_number,
            etd=etd,
        )


        request_pickup_response_200_response.additional_properties = d
        return request_pickup_response_200_response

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
