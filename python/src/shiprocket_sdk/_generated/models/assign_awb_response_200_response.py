from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.awb_assignment import AwbAssignment





T = TypeVar("T", bound="AssignAwbResponse200Response")



@_attrs_define
class AssignAwbResponse200Response:
    """ Courier-specific assignment payload.

        Attributes:
            data (AwbAssignment | Unset): Assignment details on success (awb_code, courier_company_id, courier_name,
                courier_brand_name, shipment_id, order_id, etc.). On failure contains courier_id and awb_assign_error.
            action_required (str | Unset): Action the seller must take when assignment could not complete.
     """

    data: AwbAssignment | Unset = UNSET
    action_required: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.awb_assignment import AwbAssignment # noqa: PLC0415
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        action_required = self.action_required


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if action_required is not UNSET:
            field_dict["action_required"] = action_required

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.awb_assignment import AwbAssignment # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: AwbAssignment | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = AwbAssignment.from_dict(_data)




        action_required = d.pop("action_required", UNSET)

        assign_awb_response_200_response = cls(
            data=data,
            action_required=action_required,
        )


        assign_awb_response_200_response.additional_properties = d
        return assign_awb_response_200_response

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
