from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CheckServiceabilityResponse200DataType1Item")



@_attrs_define
class CheckServiceabilityResponse200DataType1Item:
    """ One entry of the Shiprocket Quick (hyperlocal) response, returned when `data` is an array.

        Attributes:
            courier_name (str | Unset): Courier display name (Shiprocket Quick).
            rates (float | str | Unset): Delivery rate for the Quick shipment; returned as a decimal string in observed
                responses (for example `"345.3"`).
            rto_rates (float | str | Unset): RTO rate for the Quick shipment; same format as `rates`.
            etd (str | Unset): Estimated delivery date.
            etd_hours (int | Unset): Estimated delivery time in hours.
            distance (float | Unset): Distance between pickup and delivery in km.
     """

    courier_name: str | Unset = UNSET
    rates: float | str | Unset = UNSET
    rto_rates: float | str | Unset = UNSET
    etd: str | Unset = UNSET
    etd_hours: int | Unset = UNSET
    distance: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        courier_name = self.courier_name

        rates: float | str | Unset
        if isinstance(self.rates, Unset):
            rates = UNSET
        else:
            rates = self.rates

        rto_rates: float | str | Unset
        if isinstance(self.rto_rates, Unset):
            rto_rates = UNSET
        else:
            rto_rates = self.rto_rates

        etd = self.etd

        etd_hours = self.etd_hours

        distance = self.distance


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if rates is not UNSET:
            field_dict["rates"] = rates
        if rto_rates is not UNSET:
            field_dict["rto_rates"] = rto_rates
        if etd is not UNSET:
            field_dict["etd"] = etd
        if etd_hours is not UNSET:
            field_dict["etd_hours"] = etd_hours
        if distance is not UNSET:
            field_dict["distance"] = distance

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        courier_name = d.pop("courier_name", UNSET)

        def _parse_rates(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        rates = _parse_rates(d.pop("rates", UNSET))


        def _parse_rto_rates(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        rto_rates = _parse_rto_rates(d.pop("rto_rates", UNSET))


        etd = d.pop("etd", UNSET)

        etd_hours = d.pop("etd_hours", UNSET)

        distance = d.pop("distance", UNSET)

        check_serviceability_response_200_data_type_1_item = cls(
            courier_name=courier_name,
            rates=rates,
            rto_rates=rto_rates,
            etd=etd,
            etd_hours=etd_hours,
            distance=distance,
        )


        check_serviceability_response_200_data_type_1_item.additional_properties = d
        return check_serviceability_response_200_data_type_1_item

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
