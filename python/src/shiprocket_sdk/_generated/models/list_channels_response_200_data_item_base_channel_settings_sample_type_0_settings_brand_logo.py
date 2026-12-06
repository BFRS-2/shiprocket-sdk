from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo")



@_attrs_define
class ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo:
    """ The brand-logo setting.

        Attributes:
            code (str | Unset): Key the setting is stored under.
            name (str | Unset): Label of the setting.
            placeholder (str | Unset): Placeholder shown in the input.
            type_ (str | Unset): Input type of the setting.
     """

    code: str | Unset = UNSET
    name: str | Unset = UNSET
    placeholder: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        placeholder = self.placeholder

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if placeholder is not UNSET:
            field_dict["placeholder"] = placeholder
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        name = d.pop("name", UNSET)

        placeholder = d.pop("placeholder", UNSET)

        type_ = d.pop("type", UNSET)

        list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_logo = cls(
            code=code,
            name=name,
            placeholder=placeholder,
            type_=type_,
        )


        list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_logo.additional_properties = d
        return list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_logo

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
