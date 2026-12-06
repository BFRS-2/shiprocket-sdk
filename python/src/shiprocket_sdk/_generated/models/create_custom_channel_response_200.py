from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_custom_channel_response_200_status import check_create_custom_channel_response_200_status
from ..models.create_custom_channel_response_200_status import CreateCustomChannelResponse200Status
from typing import cast

if TYPE_CHECKING:
  from ..models.create_custom_channel_response_200_channel_data import CreateCustomChannelResponse200ChannelData





T = TypeVar("T", bound="CreateCustomChannelResponse200")



@_attrs_define
class CreateCustomChannelResponse200:
    """ 
        Attributes:
            id (int): ID of the new channel. Use it as the channel id when you push orders to this channel.
            status (CreateCustomChannelResponse200Status): Connection flag. Always 1 for a custom channel.
            channel_data (CreateCustomChannelResponse200ChannelData): Every field you sent in the request (body and query
                string), repeated as you sent it, plus the values set for a custom channel. It shows what you sent, not what was
                stored — for example, a brand name that is not in English is repeated here but saved as blank.
     """

    id: int
    status: CreateCustomChannelResponse200Status
    channel_data: CreateCustomChannelResponse200ChannelData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_custom_channel_response_200_channel_data import CreateCustomChannelResponse200ChannelData # noqa: PLC0415
        id = self.id

        status: int = self.status

        channel_data = self.channel_data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "channel_data": channel_data,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_custom_channel_response_200_channel_data import CreateCustomChannelResponse200ChannelData # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        status = check_create_custom_channel_response_200_status(d.pop("status"))




        channel_data = CreateCustomChannelResponse200ChannelData.from_dict(d.pop("channel_data"))




        create_custom_channel_response_200 = cls(
            id=id,
            status=status,
            channel_data=channel_data,
        )


        create_custom_channel_response_200.additional_properties = d
        return create_custom_channel_response_200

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
