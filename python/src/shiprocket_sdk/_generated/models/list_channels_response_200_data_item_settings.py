from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_channels_response_200_data_item_settings_dimensions_type_0 import ListChannelsResponse200DataItemSettingsDimensionsType0





T = TypeVar("T", bound="ListChannelsResponse200DataItemSettings")



@_attrs_define
class ListChannelsResponse200DataItemSettings:
    """ Channel settings; base fields always present, others depend on base channel type and stored settings.

        Attributes:
            dimensions (list[str] | ListChannelsResponse200DataItemSettingsDimensionsType0 | None | str | Unset):
            weight (float | None | str | Unset):
            order_status (str | Unset): Comma-joined order statuses to fetch; usually an empty string when unset (some
                channel types fill in their own default, for example 'Pending' for OpenCart).
            allow_dropship (int | Unset):
     """

    dimensions: list[str] | ListChannelsResponse200DataItemSettingsDimensionsType0 | None | str | Unset = UNSET
    weight: float | None | str | Unset = UNSET
    order_status: str | Unset = UNSET
    allow_dropship: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_channels_response_200_data_item_settings_dimensions_type_0 import ListChannelsResponse200DataItemSettingsDimensionsType0 # noqa: PLC0415
        dimensions: dict[str, Any] | list[str] | None | str | Unset
        if isinstance(self.dimensions, Unset):
            dimensions = UNSET
        elif isinstance(self.dimensions, ListChannelsResponse200DataItemSettingsDimensionsType0):
            dimensions = self.dimensions.to_dict()
        elif isinstance(self.dimensions, list):
            dimensions = self.dimensions


        else:
            dimensions = self.dimensions

        weight: float | None | str | Unset
        if isinstance(self.weight, Unset):
            weight = UNSET
        else:
            weight = self.weight

        order_status = self.order_status

        allow_dropship = self.allow_dropship


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if weight is not UNSET:
            field_dict["weight"] = weight
        if order_status is not UNSET:
            field_dict["order_status"] = order_status
        if allow_dropship is not UNSET:
            field_dict["allow_dropship"] = allow_dropship

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_channels_response_200_data_item_settings_dimensions_type_0 import ListChannelsResponse200DataItemSettingsDimensionsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_dimensions(data: object) -> list[str] | ListChannelsResponse200DataItemSettingsDimensionsType0 | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dimensions_type_0 = ListChannelsResponse200DataItemSettingsDimensionsType0.from_dict(data)



                return dimensions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dimensions_type_1 = cast(list[str], data)

                return dimensions_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | ListChannelsResponse200DataItemSettingsDimensionsType0 | None | str | Unset, data)

        dimensions = _parse_dimensions(d.pop("dimensions", UNSET))


        def _parse_weight(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        weight = _parse_weight(d.pop("weight", UNSET))


        order_status = d.pop("order_status", UNSET)

        allow_dropship = d.pop("allow_dropship", UNSET)

        list_channels_response_200_data_item_settings = cls(
            dimensions=dimensions,
            weight=weight,
            order_status=order_status,
            allow_dropship=allow_dropship,
        )


        list_channels_response_200_data_item_settings.additional_properties = d
        return list_channels_response_200_data_item_settings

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
