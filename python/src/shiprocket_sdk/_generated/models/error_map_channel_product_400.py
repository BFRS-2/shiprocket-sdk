from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_map_channel_product_400_error import check_error_map_channel_product_400_error
from ..models.error_map_channel_product_400_error import ErrorMapChannelProduct400Error
from ..models.error_map_channel_product_400_message import check_error_map_channel_product_400_message
from ..models.error_map_channel_product_400_message import ErrorMapChannelProduct400Message
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ErrorMapChannelProduct400")



@_attrs_define
class ErrorMapChannelProduct400:
    """ 
        Attributes:
            message (ErrorMapChannelProduct400Message | Unset): What went wrong, in plain text.
            status_code (int | Unset): The HTTP status code, repeated in the body.
            error (ErrorMapChannelProduct400Error | Unset): Error detail returned with the message.
     """

    message: ErrorMapChannelProduct400Message | Unset = UNSET
    status_code: int | Unset = UNSET
    error: ErrorMapChannelProduct400Error | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message: str | Unset = UNSET
        if not isinstance(self.message, Unset):
            message = self.message


        status_code = self.status_code

        error: str | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message is not UNSET:
            field_dict["message"] = message
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _message = d.pop("message", UNSET)
        message: ErrorMapChannelProduct400Message | Unset
        if isinstance(_message,  Unset):
            message = UNSET
        else:
            message = check_error_map_channel_product_400_message(_message)




        status_code = d.pop("status_code", UNSET)

        _error = d.pop("error", UNSET)
        error: ErrorMapChannelProduct400Error | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = check_error_map_channel_product_400_error(_error)




        error_map_channel_product_400 = cls(
            message=message,
            status_code=status_code,
            error=error,
        )


        error_map_channel_product_400.additional_properties = d
        return error_map_channel_product_400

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
