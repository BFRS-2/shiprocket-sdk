from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GenerateLabelResponse200")



@_attrs_define
class GenerateLabelResponse200:
    """ 
        Attributes:
            label_created (int | Unset): 1 when a label was generated, otherwise 0.
            label_url (str | Unset): URL of the generated (or merged) label PDF; present only when label_created is 1.
            response (str | Unset): Status or failure message from the label generator (e.g. 'Please schedule Pickup to
                generate labels.', 'Please try again in 5 minutes.', 'No valid shipment ids to print label', 'error while
                creating label').
            not_created (list[int] | Unset): Shipment IDs for which no label could be created.
            message (str | Unset): Human-readable message, e.g. 'Label has been created successfully!', 'Order Id not
                found', 'Channel Order Id not found', the 5-request queue-limit notice, or the queued bulk-label notice.
            pusher_id (int | Unset): Bulk action ID when the request was queued for asynchronous generation.
     """

    label_created: int | Unset = UNSET
    label_url: str | Unset = UNSET
    response: str | Unset = UNSET
    not_created: list[int] | Unset = UNSET
    message: str | Unset = UNSET
    pusher_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        label_created = self.label_created

        label_url = self.label_url

        response = self.response

        not_created: list[int] | Unset = UNSET
        if not isinstance(self.not_created, Unset):
            not_created = self.not_created



        message = self.message

        pusher_id = self.pusher_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if label_created is not UNSET:
            field_dict["label_created"] = label_created
        if label_url is not UNSET:
            field_dict["label_url"] = label_url
        if response is not UNSET:
            field_dict["response"] = response
        if not_created is not UNSET:
            field_dict["not_created"] = not_created
        if message is not UNSET:
            field_dict["message"] = message
        if pusher_id is not UNSET:
            field_dict["pusher_id"] = pusher_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label_created = d.pop("label_created", UNSET)

        label_url = d.pop("label_url", UNSET)

        response = d.pop("response", UNSET)

        not_created = cast(list[int], d.pop("not_created", UNSET))


        message = d.pop("message", UNSET)

        pusher_id = d.pop("pusher_id", UNSET)

        generate_label_response_200 = cls(
            label_created=label_created,
            label_url=label_url,
            response=response,
            not_created=not_created,
            message=message,
            pusher_id=pusher_id,
        )


        generate_label_response_200.additional_properties = d
        return generate_label_response_200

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
