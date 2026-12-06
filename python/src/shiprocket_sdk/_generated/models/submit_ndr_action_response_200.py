from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.submit_ndr_action_response_200_errors import SubmitNdrActionResponse200Errors





T = TypeVar("T", bound="SubmitNdrActionResponse200")



@_attrs_define
class SubmitNdrActionResponse200:
    """ 
        Attributes:
            status (str | Unset): Success message, e.g. 'Data Updated Sucessfully'.
            success (bool | Unset): true on success, false on validation or downstream failure (absent on the 'Invalid AWB'
                response).
            message (str | Unset): Human-readable validation/business-rule error message (failure only).
            errors (SubmitNdrActionResponse200Errors | Unset): Map of field/group name (e.g. phone, NDR, Action, Escalation,
                Proof, Address, preferred_date, AWB) to list of error messages (failure only).
            error (str | Unset): Post-update failure message: 'Shipment not found', 'Something went wrong' (order not found)
                or 'Data updated but SMS not sent.'
     """

    status: str | Unset = UNSET
    success: bool | Unset = UNSET
    message: str | Unset = UNSET
    errors: SubmitNdrActionResponse200Errors | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.submit_ndr_action_response_200_errors import SubmitNdrActionResponse200Errors # noqa: PLC0415
        status = self.status

        success = self.success

        message = self.message

        errors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors.to_dict()

        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if success is not UNSET:
            field_dict["success"] = success
        if message is not UNSET:
            field_dict["message"] = message
        if errors is not UNSET:
            field_dict["errors"] = errors
        if error is not UNSET:
            field_dict["Error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_ndr_action_response_200_errors import SubmitNdrActionResponse200Errors # noqa: PLC0415
        d = dict(src_dict)
        status = d.pop("status", UNSET)

        success = d.pop("success", UNSET)

        message = d.pop("message", UNSET)

        _errors = d.pop("errors", UNSET)
        errors: SubmitNdrActionResponse200Errors | Unset
        if isinstance(_errors,  Unset):
            errors = UNSET
        else:
            errors = SubmitNdrActionResponse200Errors.from_dict(_errors)




        error = d.pop("Error", UNSET)

        submit_ndr_action_response_200 = cls(
            status=status,
            success=success,
            message=message,
            errors=errors,
            error=error,
        )


        submit_ndr_action_response_200.additional_properties = d
        return submit_ndr_action_response_200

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
