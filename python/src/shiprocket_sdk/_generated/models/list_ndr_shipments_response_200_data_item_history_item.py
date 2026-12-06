from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_ndr_shipments_response_200_data_item_history_item_sms_response import check_list_ndr_shipments_response_200_data_item_history_item_sms_response
from ..models.list_ndr_shipments_response_200_data_item_history_item_sms_response import ListNdrShipmentsResponse200DataItemHistoryItemSmsResponse
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListNdrShipmentsResponse200DataItemHistoryItem")



@_attrs_define
class ListNdrShipmentsResponse200DataItemHistoryItem:
    """ 
        Attributes:
            id (int | Unset):
            ndr_id (int | Unset):
            ndr_reason (str | Unset): Mapped reason label of the history row; empty string when unmapped.
            action_by (int | Unset): Actor code: 1 seller, 2 buyer, 3 Shiprocket, 4 third party, 5 KAM.
            ndr_attempt (int | Unset): History row attempt number.
            medium (None | str | Unset):
            ndr_push_status (int | Unset):
            comment (str | Unset):
            call_center_call_recording (str | Unset): Not populated by this endpoint; effectively always an empty string.
            call_center_recording_date (str | Unset): Not populated by this endpoint; effectively always an empty string.
            proof_recording (None | str | Unset): Proof recording URL from the parent NDR record.
            proof_image (None | str | Unset): Proof image URL from the parent NDR record.
            sms_response (ListNdrShipmentsResponse200DataItemHistoryItemSmsResponse | Unset): 'Re-attempt' when source=4,
                action_by=2 and action='re-attempt'; 'RTO' when source=4, action_by=2 and action is null; otherwise 'No
                Response'.
            ndr_raised_at (str | Unset):
     """

    id: int | Unset = UNSET
    ndr_id: int | Unset = UNSET
    ndr_reason: str | Unset = UNSET
    action_by: int | Unset = UNSET
    ndr_attempt: int | Unset = UNSET
    medium: None | str | Unset = UNSET
    ndr_push_status: int | Unset = UNSET
    comment: str | Unset = UNSET
    call_center_call_recording: str | Unset = UNSET
    call_center_recording_date: str | Unset = UNSET
    proof_recording: None | str | Unset = UNSET
    proof_image: None | str | Unset = UNSET
    sms_response: ListNdrShipmentsResponse200DataItemHistoryItemSmsResponse | Unset = UNSET
    ndr_raised_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        ndr_id = self.ndr_id

        ndr_reason = self.ndr_reason

        action_by = self.action_by

        ndr_attempt = self.ndr_attempt

        medium: None | str | Unset
        if isinstance(self.medium, Unset):
            medium = UNSET
        else:
            medium = self.medium

        ndr_push_status = self.ndr_push_status

        comment = self.comment

        call_center_call_recording = self.call_center_call_recording

        call_center_recording_date = self.call_center_recording_date

        proof_recording: None | str | Unset
        if isinstance(self.proof_recording, Unset):
            proof_recording = UNSET
        else:
            proof_recording = self.proof_recording

        proof_image: None | str | Unset
        if isinstance(self.proof_image, Unset):
            proof_image = UNSET
        else:
            proof_image = self.proof_image

        sms_response: str | Unset = UNSET
        if not isinstance(self.sms_response, Unset):
            sms_response = self.sms_response


        ndr_raised_at = self.ndr_raised_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if ndr_id is not UNSET:
            field_dict["ndr_id"] = ndr_id
        if ndr_reason is not UNSET:
            field_dict["ndr_reason"] = ndr_reason
        if action_by is not UNSET:
            field_dict["action_by"] = action_by
        if ndr_attempt is not UNSET:
            field_dict["ndr_attempt"] = ndr_attempt
        if medium is not UNSET:
            field_dict["medium"] = medium
        if ndr_push_status is not UNSET:
            field_dict["ndr_push_status"] = ndr_push_status
        if comment is not UNSET:
            field_dict["comment"] = comment
        if call_center_call_recording is not UNSET:
            field_dict["call_center_call_recording"] = call_center_call_recording
        if call_center_recording_date is not UNSET:
            field_dict["call_center_recording_date"] = call_center_recording_date
        if proof_recording is not UNSET:
            field_dict["proof_recording"] = proof_recording
        if proof_image is not UNSET:
            field_dict["proof_image"] = proof_image
        if sms_response is not UNSET:
            field_dict["sms_response"] = sms_response
        if ndr_raised_at is not UNSET:
            field_dict["ndr_raised_at"] = ndr_raised_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        ndr_id = d.pop("ndr_id", UNSET)

        ndr_reason = d.pop("ndr_reason", UNSET)

        action_by = d.pop("action_by", UNSET)

        ndr_attempt = d.pop("ndr_attempt", UNSET)

        def _parse_medium(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        medium = _parse_medium(d.pop("medium", UNSET))


        ndr_push_status = d.pop("ndr_push_status", UNSET)

        comment = d.pop("comment", UNSET)

        call_center_call_recording = d.pop("call_center_call_recording", UNSET)

        call_center_recording_date = d.pop("call_center_recording_date", UNSET)

        def _parse_proof_recording(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        proof_recording = _parse_proof_recording(d.pop("proof_recording", UNSET))


        def _parse_proof_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        proof_image = _parse_proof_image(d.pop("proof_image", UNSET))


        _sms_response = d.pop("sms_response", UNSET)
        sms_response: ListNdrShipmentsResponse200DataItemHistoryItemSmsResponse | Unset
        if isinstance(_sms_response,  Unset):
            sms_response = UNSET
        else:
            sms_response = check_list_ndr_shipments_response_200_data_item_history_item_sms_response(_sms_response)




        ndr_raised_at = d.pop("ndr_raised_at", UNSET)

        list_ndr_shipments_response_200_data_item_history_item = cls(
            id=id,
            ndr_id=ndr_id,
            ndr_reason=ndr_reason,
            action_by=action_by,
            ndr_attempt=ndr_attempt,
            medium=medium,
            ndr_push_status=ndr_push_status,
            comment=comment,
            call_center_call_recording=call_center_call_recording,
            call_center_recording_date=call_center_recording_date,
            proof_recording=proof_recording,
            proof_image=proof_image,
            sms_response=sms_response,
            ndr_raised_at=ndr_raised_at,
        )


        list_ndr_shipments_response_200_data_item_history_item.additional_properties = d
        return list_ndr_shipments_response_200_data_item_history_item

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
