from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings





T = TypeVar("T", bound="ListChannelsResponse200DataItemBaseChannelSettingsSampleType0")



@_attrs_define
class ListChannelsResponse200DataItemBaseChannelSettingsSampleType0:
    """ The settings the channel type asks for, as the reference panel shows them. Empty for a channel type that needs none.

        Attributes:
            name (str | Unset): Label of the settings group.
            help_ (str | Unset): Help text shown with the settings group.
            settings (ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings | Unset): One entry per setting
                the channel type accepts.
     """

    name: str | Unset = UNSET
    help_: str | Unset = UNSET
    settings: ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings # noqa: PLC0415
        name = self.name

        help_ = self.help_

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if help_ is not UNSET:
            field_dict["help"] = help_
        if settings is not UNSET:
            field_dict["settings"] = settings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        help_ = d.pop("help", UNSET)

        _settings = d.pop("settings", UNSET)
        settings: ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings | Unset
        if isinstance(_settings,  Unset):
            settings = UNSET
        else:
            settings = ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings.from_dict(_settings)




        list_channels_response_200_data_item_base_channel_settings_sample_type_0 = cls(
            name=name,
            help_=help_,
            settings=settings,
        )


        list_channels_response_200_data_item_base_channel_settings_sample_type_0.additional_properties = d
        return list_channels_response_200_data_item_base_channel_settings_sample_type_0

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
