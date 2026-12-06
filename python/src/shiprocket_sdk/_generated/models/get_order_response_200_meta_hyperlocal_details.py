from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_order_response_200_meta_hyperlocal_details_hyperlocal_price_breakdown_type_0 import GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0





T = TypeVar("T", bound="GetOrderResponse200MetaHyperlocalDetails")



@_attrs_define
class GetOrderResponse200MetaHyperlocalDetails:
    """ Populated only for hyperlocal orders; otherwise an empty array.

        Attributes:
            awb (str | Unset):
            hyperlocal_pickup_otp (str | Unset):
            hyperlocal_drop_otp (str | Unset):
            hyperlocal_price_breakdown (GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0 | None |
                Unset):
            rates_breakdown (list[Any] | Unset):
            distance (str | Unset):
            rates (str | Unset):
            delivery_lat (str | Unset):
     """

    awb: str | Unset = UNSET
    hyperlocal_pickup_otp: str | Unset = UNSET
    hyperlocal_drop_otp: str | Unset = UNSET
    hyperlocal_price_breakdown: GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0 | None | Unset = UNSET
    rates_breakdown: list[Any] | Unset = UNSET
    distance: str | Unset = UNSET
    rates: str | Unset = UNSET
    delivery_lat: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_order_response_200_meta_hyperlocal_details_hyperlocal_price_breakdown_type_0 import GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0 # noqa: PLC0415
        awb = self.awb

        hyperlocal_pickup_otp = self.hyperlocal_pickup_otp

        hyperlocal_drop_otp = self.hyperlocal_drop_otp

        hyperlocal_price_breakdown: dict[str, Any] | None | Unset
        if isinstance(self.hyperlocal_price_breakdown, Unset):
            hyperlocal_price_breakdown = UNSET
        elif isinstance(self.hyperlocal_price_breakdown, GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0):
            hyperlocal_price_breakdown = self.hyperlocal_price_breakdown.to_dict()
        else:
            hyperlocal_price_breakdown = self.hyperlocal_price_breakdown

        rates_breakdown: list[Any] | Unset = UNSET
        if not isinstance(self.rates_breakdown, Unset):
            rates_breakdown = self.rates_breakdown



        distance = self.distance

        rates = self.rates

        delivery_lat = self.delivery_lat


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if awb is not UNSET:
            field_dict["awb"] = awb
        if hyperlocal_pickup_otp is not UNSET:
            field_dict["hyperlocal_pickup_otp"] = hyperlocal_pickup_otp
        if hyperlocal_drop_otp is not UNSET:
            field_dict["hyperlocal_drop_otp"] = hyperlocal_drop_otp
        if hyperlocal_price_breakdown is not UNSET:
            field_dict["hyperlocal_price_breakdown"] = hyperlocal_price_breakdown
        if rates_breakdown is not UNSET:
            field_dict["rates_breakdown"] = rates_breakdown
        if distance is not UNSET:
            field_dict["distance"] = distance
        if rates is not UNSET:
            field_dict["rates"] = rates
        if delivery_lat is not UNSET:
            field_dict["delivery_lat"] = delivery_lat

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_order_response_200_meta_hyperlocal_details_hyperlocal_price_breakdown_type_0 import GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0 # noqa: PLC0415
        d = dict(src_dict)
        awb = d.pop("awb", UNSET)

        hyperlocal_pickup_otp = d.pop("hyperlocal_pickup_otp", UNSET)

        hyperlocal_drop_otp = d.pop("hyperlocal_drop_otp", UNSET)

        def _parse_hyperlocal_price_breakdown(data: object) -> GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                hyperlocal_price_breakdown_type_0 = GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0.from_dict(data)



                return hyperlocal_price_breakdown_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetOrderResponse200MetaHyperlocalDetailsHyperlocalPriceBreakdownType0 | None | Unset, data)

        hyperlocal_price_breakdown = _parse_hyperlocal_price_breakdown(d.pop("hyperlocal_price_breakdown", UNSET))


        rates_breakdown = cast(list[Any], d.pop("rates_breakdown", UNSET))


        distance = d.pop("distance", UNSET)

        rates = d.pop("rates", UNSET)

        delivery_lat = d.pop("delivery_lat", UNSET)

        get_order_response_200_meta_hyperlocal_details = cls(
            awb=awb,
            hyperlocal_pickup_otp=hyperlocal_pickup_otp,
            hyperlocal_drop_otp=hyperlocal_drop_otp,
            hyperlocal_price_breakdown=hyperlocal_price_breakdown,
            rates_breakdown=rates_breakdown,
            distance=distance,
            rates=rates,
            delivery_lat=delivery_lat,
        )


        get_order_response_200_meta_hyperlocal_details.additional_properties = d
        return get_order_response_200_meta_hyperlocal_details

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
