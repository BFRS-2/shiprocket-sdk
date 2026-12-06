from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ErrorTrackingAuth")



@_attrs_define
class ErrorTrackingAuth:
    """ 
        Attributes:
            error_id (str): Returned by the tracking gateway for a missing or invalid token.
            message (str): Why the request failed.
            status_code (int): HTTP status, repeated in the body.
            timestamp (str): Returned by the tracking gateway for a missing or invalid token.
     """

    error_id: str
    message: str
    status_code: int
    timestamp: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        error_id = self.error_id

        message = self.message

        status_code = self.status_code

        timestamp = self.timestamp


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "error_id": error_id,
            "message": message,
            "status_code": status_code,
            "timestamp": timestamp,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error_id = d.pop("error_id")

        message = d.pop("message")

        status_code = d.pop("status_code")

        timestamp = d.pop("timestamp")

        error_tracking_auth = cls(
            error_id=error_id,
            message=message,
            status_code=status_code,
            timestamp=timestamp,
        )


        error_tracking_auth.additional_properties = d
        return error_tracking_auth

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
