from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.error_request_pickup_500_response import ErrorRequestPickup500Response





T = TypeVar("T", bound="ErrorRequestPickup500")



@_attrs_define
class ErrorRequestPickup500:
    """ 
        Attributes:
            pickup_status (int | Unset):
            response (ErrorRequestPickup500Response | Unset):
     """

    pickup_status: int | Unset = UNSET
    response: ErrorRequestPickup500Response | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_request_pickup_500_response import ErrorRequestPickup500Response # noqa: PLC0415
        pickup_status = self.pickup_status

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pickup_status is not UNSET:
            field_dict["pickup_status"] = pickup_status
        if response is not UNSET:
            field_dict["response"] = response

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_request_pickup_500_response import ErrorRequestPickup500Response # noqa: PLC0415
        d = dict(src_dict)
        pickup_status = d.pop("pickup_status", UNSET)

        _response = d.pop("response", UNSET)
        response: ErrorRequestPickup500Response | Unset
        if isinstance(_response,  Unset):
            response = UNSET
        else:
            response = ErrorRequestPickup500Response.from_dict(_response)




        error_request_pickup_500 = cls(
            pickup_status=pickup_status,
            response=response,
        )


        error_request_pickup_500.additional_properties = d
        return error_request_pickup_500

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
