from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CancelOrdersResponse200")



@_attrs_define
class CancelOrdersResponse200:
    """ 
        Attributes:
            status_code (int | Unset): 200
            message (str | Unset): e.g. 'Order cancelled successfully.', 'Please wait while your orders are being cancelled.
                Only first 500 orders will be considered', 'Order already in cancelled state', 'Order has been successfully
                requested for RTO'
            is_duplicate_request (int | Unset): Present (1) when the order was already cancelled / cancellation already
                requested.
            status (int | Unset): Legacy AWB flow only: 200 on success, 400 on failure.
            error_msg (str | Unset): Legacy AWB flow only: 'Shipment has been cancelled.' or the failure reason.
     """

    status_code: int | Unset = UNSET
    message: str | Unset = UNSET
    is_duplicate_request: int | Unset = UNSET
    status: int | Unset = UNSET
    error_msg: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status_code = self.status_code

        message = self.message

        is_duplicate_request = self.is_duplicate_request

        status = self.status

        error_msg = self.error_msg


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if message is not UNSET:
            field_dict["message"] = message
        if is_duplicate_request is not UNSET:
            field_dict["is_duplicate_request"] = is_duplicate_request
        if status is not UNSET:
            field_dict["status"] = status
        if error_msg is not UNSET:
            field_dict["error_msg"] = error_msg

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status_code = d.pop("status_code", UNSET)

        message = d.pop("message", UNSET)

        is_duplicate_request = d.pop("is_duplicate_request", UNSET)

        status = d.pop("status", UNSET)

        error_msg = d.pop("error_msg", UNSET)

        cancel_orders_response_200 = cls(
            status_code=status_code,
            message=message,
            is_duplicate_request=is_duplicate_request,
            status=status,
            error_msg=error_msg,
        )


        cancel_orders_response_200.additional_properties = d
        return cancel_orders_response_200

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
