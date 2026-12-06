from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.assign_international_awb_response_200_response import AssignInternationalAwbResponse200Response





T = TypeVar("T", bound="AssignInternationalAwbResponse200")



@_attrs_define
class AssignInternationalAwbResponse200:
    """ 
        Attributes:
            awb_assign_status (int | Unset): 1 when an AWB was assigned, 0 when the assignment failed.
            response (AssignInternationalAwbResponse200Response | Unset):
            status_code (int | Unset): Present as 350 (`Recharge_Error`) when the seller wallet does not hold the minimum
                required balance.
            success (bool | Unset): Present (true) only on the queued bulk-assignment response.
            message (str | Unset): Human-readable outcome. Always set for international orders; also used for the wallet-
                recharge prompt and for the queued bulk response ("Please wait! Your Bulk request has been taken by system.").
            error (str | Unset): Short failure reason when awb_assign_status is 0 (e.g. "AWB is already assigned", "No
                product for given orders").
            action_required (str | Unset): Action-required hint copied from `response.action_required`; set (possibly empty)
                for international orders.
     """

    awb_assign_status: int | Unset = UNSET
    response: AssignInternationalAwbResponse200Response | Unset = UNSET
    status_code: int | Unset = UNSET
    success: bool | Unset = UNSET
    message: str | Unset = UNSET
    error: str | Unset = UNSET
    action_required: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.assign_international_awb_response_200_response import AssignInternationalAwbResponse200Response # noqa: PLC0415
        awb_assign_status = self.awb_assign_status

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        status_code = self.status_code

        success = self.success

        message = self.message

        error = self.error

        action_required = self.action_required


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
        if success is not UNSET:
            field_dict["success"] = success
        if message is not UNSET:
            field_dict["message"] = message
        if error is not UNSET:
            field_dict["error"] = error
        if action_required is not UNSET:
            field_dict["action_required"] = action_required

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.assign_international_awb_response_200_response import AssignInternationalAwbResponse200Response # noqa: PLC0415
        d = dict(src_dict)
        awb_assign_status = d.pop("awb_assign_status", UNSET)

        _response = d.pop("response", UNSET)
        response: AssignInternationalAwbResponse200Response | Unset
        if isinstance(_response,  Unset):
            response = UNSET
        else:
            response = AssignInternationalAwbResponse200Response.from_dict(_response)




        status_code = d.pop("status_code", UNSET)

        success = d.pop("success", UNSET)

        message = d.pop("message", UNSET)

        error = d.pop("error", UNSET)

        action_required = d.pop("action_required", UNSET)

        assign_international_awb_response_200 = cls(
            awb_assign_status=awb_assign_status,
            response=response,
            status_code=status_code,
            success=success,
            message=message,
            error=error,
            action_required=action_required,
        )


        assign_international_awb_response_200.additional_properties = d
        return assign_international_awb_response_200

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
