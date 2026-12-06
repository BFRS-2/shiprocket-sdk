from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_logo import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo
  from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_name import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandName





T = TypeVar("T", bound="ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings")



@_attrs_define
class ListChannelsResponse200DataItemBaseChannelSettingsSampleType0Settings:
    """ One entry per setting the channel type accepts.

        Attributes:
            brand_name (ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandName | Unset): The brand-
                name setting.
            brand_logo (ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo | Unset): The brand-
                logo setting.
     """

    brand_name: ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandName | Unset = UNSET
    brand_logo: ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_logo import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_name import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandName # noqa: PLC0415
        brand_name: dict[str, Any] | Unset = UNSET
        if not isinstance(self.brand_name, Unset):
            brand_name = self.brand_name.to_dict()

        brand_logo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.brand_logo, Unset):
            brand_logo = self.brand_logo.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if brand_name is not UNSET:
            field_dict["brand_name"] = brand_name
        if brand_logo is not UNSET:
            field_dict["brand_logo"] = brand_logo

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_logo import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings_brand_name import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandName # noqa: PLC0415
        d = dict(src_dict)
        _brand_name = d.pop("brand_name", UNSET)
        brand_name: ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandName | Unset
        if isinstance(_brand_name,  Unset):
            brand_name = UNSET
        else:
            brand_name = ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandName.from_dict(_brand_name)




        _brand_logo = d.pop("brand_logo", UNSET)
        brand_logo: ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo | Unset
        if isinstance(_brand_logo,  Unset):
            brand_logo = UNSET
        else:
            brand_logo = ListChannelsResponse200DataItemBaseChannelSettingsSampleType0SettingsBrandLogo.from_dict(_brand_logo)




        list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings = cls(
            brand_name=brand_name,
            brand_logo=brand_logo,
        )


        list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings.additional_properties = d
        return list_channels_response_200_data_item_base_channel_settings_sample_type_0_settings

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
