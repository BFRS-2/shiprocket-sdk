from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.check_international_serviceability_response_200_data import CheckInternationalServiceabilityResponse200Data





T = TypeVar("T", bound="CheckInternationalServiceabilityResponse200")



@_attrs_define
class CheckInternationalServiceabilityResponse200:
    """ 
        Attributes:
            status (int | Unset): Always 200 on the successful paths.
            data (CheckInternationalServiceabilityResponse200Data | Unset):
            currency (str | Unset): Empty string on the rate-calculator path; the order's currency on the order_id path.
            is_heavy (bool | Unset): Present only on the heavy/ocean freight-quote placeholder variant of the order_id path,
                where data is absent and only message/is_heavy/status are returned.
            is_marine (bool | Unset): Present only on the marine (ocean B2B) variant of the order_id path.
     """

    status: int | Unset = UNSET
    data: CheckInternationalServiceabilityResponse200Data | Unset = UNSET
    currency: str | Unset = UNSET
    is_heavy: bool | Unset = UNSET
    is_marine: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.check_international_serviceability_response_200_data import CheckInternationalServiceabilityResponse200Data # noqa: PLC0415
        status = self.status

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        currency = self.currency

        is_heavy = self.is_heavy

        is_marine = self.is_marine


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if data is not UNSET:
            field_dict["data"] = data
        if currency is not UNSET:
            field_dict["currency"] = currency
        if is_heavy is not UNSET:
            field_dict["is_heavy"] = is_heavy
        if is_marine is not UNSET:
            field_dict["is_marine"] = is_marine

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.check_international_serviceability_response_200_data import CheckInternationalServiceabilityResponse200Data # noqa: PLC0415
        d = dict(src_dict)
        status = d.pop("status", UNSET)

        _data = d.pop("data", UNSET)
        data: CheckInternationalServiceabilityResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = CheckInternationalServiceabilityResponse200Data.from_dict(_data)




        currency = d.pop("currency", UNSET)

        is_heavy = d.pop("is_heavy", UNSET)

        is_marine = d.pop("is_marine", UNSET)

        check_international_serviceability_response_200 = cls(
            status=status,
            data=data,
            currency=currency,
            is_heavy=is_heavy,
            is_marine=is_marine,
        )


        check_international_serviceability_response_200.additional_properties = d
        return check_international_serviceability_response_200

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
