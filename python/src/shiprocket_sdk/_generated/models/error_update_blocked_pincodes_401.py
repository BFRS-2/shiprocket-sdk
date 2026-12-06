from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_update_blocked_pincodes_401_message import check_error_update_blocked_pincodes_401_message
from ..models.error_update_blocked_pincodes_401_message import ErrorUpdateBlockedPincodes401Message
from typing import cast






T = TypeVar("T", bound="ErrorUpdateBlockedPincodes401")



@_attrs_define
class ErrorUpdateBlockedPincodes401:
    """ 
        Attributes:
            status (int): HTTP status, repeated in the body.
            success_count (int): Always 0 on this status.
            failed_count (int): Always 0 on this status.
            message (ErrorUpdateBlockedPincodes401Message): Why the request failed.
     """

    status: int
    success_count: int
    failed_count: int
    message: ErrorUpdateBlockedPincodes401Message
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        success_count = self.success_count

        failed_count = self.failed_count

        message: str = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "success_count": success_count,
            "failed_count": failed_count,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        success_count = d.pop("success_count")

        failed_count = d.pop("failed_count")

        message = check_error_update_blocked_pincodes_401_message(d.pop("message"))




        error_update_blocked_pincodes_401 = cls(
            status=status,
            success_count=success_count,
            failed_count=failed_count,
            message=message,
        )


        error_update_blocked_pincodes_401.additional_properties = d
        return error_update_blocked_pincodes_401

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
