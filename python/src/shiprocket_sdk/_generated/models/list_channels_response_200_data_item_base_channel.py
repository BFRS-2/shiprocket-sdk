from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_channels_response_200_data_item_base_channel_auth_sample_type_0 import ListChannelsResponse200DataItemBaseChannelAuthSampleType0
  from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0 import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0





T = TypeVar("T", bound="ListChannelsResponse200DataItemBaseChannel")



@_attrs_define
class ListChannelsResponse200DataItemBaseChannel:
    """ 
        Attributes:
            id (int | Unset):
            name (str | Unset):
            code (str | Unset):
            type_ (str | Unset):
            logo (str | Unset):
            settings_sample (list[str] | ListChannelsResponse200DataItemBaseChannelSettingsSampleType0 | None | Unset): The
                settings the channel type asks for, as the reference panel shows them. Empty for a channel type that needs none.
            auth_sample (list[str] | ListChannelsResponse200DataItemBaseChannelAuthSampleType0 | None | Unset): The
                credentials the channel type asks for. Empty for a custom channel, which has none.
            description (str | Unset):
     """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    code: str | Unset = UNSET
    type_: str | Unset = UNSET
    logo: str | Unset = UNSET
    settings_sample: list[str] | ListChannelsResponse200DataItemBaseChannelSettingsSampleType0 | None | Unset = UNSET
    auth_sample: list[str] | ListChannelsResponse200DataItemBaseChannelAuthSampleType0 | None | Unset = UNSET
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_channels_response_200_data_item_base_channel_auth_sample_type_0 import ListChannelsResponse200DataItemBaseChannelAuthSampleType0 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0 import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0 # noqa: PLC0415
        id = self.id

        name = self.name

        code = self.code

        type_ = self.type_

        logo = self.logo

        settings_sample: dict[str, Any] | list[str] | None | Unset
        if isinstance(self.settings_sample, Unset):
            settings_sample = UNSET
        elif isinstance(self.settings_sample, ListChannelsResponse200DataItemBaseChannelSettingsSampleType0):
            settings_sample = self.settings_sample.to_dict()
        elif isinstance(self.settings_sample, list):
            settings_sample = self.settings_sample


        else:
            settings_sample = self.settings_sample

        auth_sample: dict[str, Any] | list[str] | None | Unset
        if isinstance(self.auth_sample, Unset):
            auth_sample = UNSET
        elif isinstance(self.auth_sample, ListChannelsResponse200DataItemBaseChannelAuthSampleType0):
            auth_sample = self.auth_sample.to_dict()
        elif isinstance(self.auth_sample, list):
            auth_sample = self.auth_sample


        else:
            auth_sample = self.auth_sample

        description = self.description


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if code is not UNSET:
            field_dict["code"] = code
        if type_ is not UNSET:
            field_dict["type"] = type_
        if logo is not UNSET:
            field_dict["logo"] = logo
        if settings_sample is not UNSET:
            field_dict["settings_sample"] = settings_sample
        if auth_sample is not UNSET:
            field_dict["auth_sample"] = auth_sample
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_channels_response_200_data_item_base_channel_auth_sample_type_0 import ListChannelsResponse200DataItemBaseChannelAuthSampleType0 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_base_channel_settings_sample_type_0 import ListChannelsResponse200DataItemBaseChannelSettingsSampleType0 # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        code = d.pop("code", UNSET)

        type_ = d.pop("type", UNSET)

        logo = d.pop("logo", UNSET)

        def _parse_settings_sample(data: object) -> list[str] | ListChannelsResponse200DataItemBaseChannelSettingsSampleType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_sample_type_0 = ListChannelsResponse200DataItemBaseChannelSettingsSampleType0.from_dict(data)



                return settings_sample_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                settings_sample_type_1 = cast(list[str], data)

                return settings_sample_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | ListChannelsResponse200DataItemBaseChannelSettingsSampleType0 | None | Unset, data)

        settings_sample = _parse_settings_sample(d.pop("settings_sample", UNSET))


        def _parse_auth_sample(data: object) -> list[str] | ListChannelsResponse200DataItemBaseChannelAuthSampleType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                auth_sample_type_0 = ListChannelsResponse200DataItemBaseChannelAuthSampleType0.from_dict(data)



                return auth_sample_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                auth_sample_type_1 = cast(list[str], data)

                return auth_sample_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | ListChannelsResponse200DataItemBaseChannelAuthSampleType0 | None | Unset, data)

        auth_sample = _parse_auth_sample(d.pop("auth_sample", UNSET))


        description = d.pop("description", UNSET)

        list_channels_response_200_data_item_base_channel = cls(
            id=id,
            name=name,
            code=code,
            type_=type_,
            logo=logo,
            settings_sample=settings_sample,
            auth_sample=auth_sample,
            description=description,
        )


        list_channels_response_200_data_item_base_channel.additional_properties = d
        return list_channels_response_200_data_item_base_channel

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
