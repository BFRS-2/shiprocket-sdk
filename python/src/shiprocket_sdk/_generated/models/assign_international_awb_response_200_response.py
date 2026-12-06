from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.assign_international_awb_response_200_response_data import AssignInternationalAwbResponse200ResponseData





T = TypeVar("T", bound="AssignInternationalAwbResponse200Response")



@_attrs_define
class AssignInternationalAwbResponse200Response:
    """ 
        Attributes:
            data (AssignInternationalAwbResponse200ResponseData | Unset): Assignment payload on success. On some failure
                paths the courier adapter returns a plain string here instead of an object.
     """

    data: AssignInternationalAwbResponse200ResponseData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.assign_international_awb_response_200_response_data import AssignInternationalAwbResponse200ResponseData # noqa: PLC0415
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.assign_international_awb_response_200_response_data import AssignInternationalAwbResponse200ResponseData # noqa: PLC0415
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: AssignInternationalAwbResponse200ResponseData | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = AssignInternationalAwbResponse200ResponseData.from_dict(_data)




        assign_international_awb_response_200_response = cls(
            data=data,
        )


        assign_international_awb_response_200_response.additional_properties = d
        return assign_international_awb_response_200_response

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
