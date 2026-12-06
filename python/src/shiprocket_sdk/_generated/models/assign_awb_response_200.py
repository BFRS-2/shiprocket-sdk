from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.assign_awb_response_200_response import AssignAwbResponse200Response





T = TypeVar("T", bound="AssignAwbResponse200")



@_attrs_define
class AssignAwbResponse200:
    """ 
        Attributes:
            awb_assign_status (int | Unset): 1 when the AWB was assigned, 0 on failure.
            response (AssignAwbResponse200Response | Unset): Courier-specific assignment payload.
            status_code (int | Unset):
            message (str | Unset): Human-readable outcome. Set for wallet failures, 'No product for given orders', and for
                international orders ('Awb Assigned Successfully' / failure text).
            action_required (str | Unset): Copied from response.action_required for international orders (empty string when
                none).
            error (str | Unset): Present only on the 'No product for given orders' failure envelope.
     """

    awb_assign_status: int | Unset = UNSET
    response: AssignAwbResponse200Response | Unset = UNSET
    status_code: int | Unset = UNSET
    message: str | Unset = UNSET
    action_required: str | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.assign_awb_response_200_response import AssignAwbResponse200Response # noqa: PLC0415
        awb_assign_status = self.awb_assign_status

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        status_code = self.status_code

        message = self.message

        action_required = self.action_required

        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if awb_assign_status is not UNSET:
            field_dict["awb_assign_status"] = awb_assign_status
        if response is not UNSET:
            field_dict["response"] = response
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if message is not UNSET:
            field_dict["message"] = message
        if action_required is not UNSET:
            field_dict["action_required"] = action_required
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.assign_awb_response_200_response import AssignAwbResponse200Response # noqa: PLC0415
        d = dict(src_dict)
        awb_assign_status = d.pop("awb_assign_status", UNSET)

        _response = d.pop("response", UNSET)
        response: AssignAwbResponse200Response | Unset
        if isinstance(_response,  Unset):
            response = UNSET
        else:
            response = AssignAwbResponse200Response.from_dict(_response)




        status_code = d.pop("status_code", UNSET)

        message = d.pop("message", UNSET)

        action_required = d.pop("action_required", UNSET)

        error = d.pop("error", UNSET)

        assign_awb_response_200 = cls(
            awb_assign_status=awb_assign_status,
            response=response,
            status_code=status_code,
            message=message,
            action_required=action_required,
            error=error,
        )


        assign_awb_response_200.additional_properties = d
        return assign_awb_response_200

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
