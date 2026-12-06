from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.submit_ndr_action_body_action import check_submit_ndr_action_body_action
from ..models.submit_ndr_action_body_action import SubmitNdrActionBodyAction
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="SubmitNdrActionBody")



@_attrs_define
class SubmitNdrActionBody:
    """ 
        Attributes:
            action (SubmitNdrActionBodyAction): NDR action to apply. 're-attempt' requests redelivery, 'fake-attempt' raises
                a courier escalation with proof (downgraded to 're-attempt' for India Post couriers), any other value such as
                'return' is delegated to the shipment NDR action handler (responds 202/400). Missing or unknown values fall into
                the delegated path and return 400 'Invalid action'.
            comments (str): Any comment can be mentioned. Falls back to `remarks` when empty.
            phone (str | Unset): The phone number will be updated at the time of re-attempt and fake-attempt. Must be a
                10-digit Indian mobile number starting with 6, 7, 8 or 9.
            deferred_date (datetime.date | Unset): Deferred date will be updated as the preferred delivery date at the time
                of fake-attempt and re-attempt (YYYY-MM-DD). It must be a real date after today (today is refused), not later
                than the last allowed re-attempt date, and not a Sunday.
            address1 (str | Unset): address1 will be updated at the time of re-attempt and fake-attempt. It must not contain
                the word 'pincode' or a 6-digit number, because the pincode cannot be changed.
            address2 (str | Unset): address2 will be updated at the time of re-attempt and fake-attempt. Same rule as
                address1: no 'pincode' word and no 6-digit number.
            remarks (str | Unset): Remarks will be updated at the time of a fake attempt. Mandatory for fake-attempt; for
                re-attempt it defaults to 'Delivery Requested'.
            proof_image (str | Unset): URL of the image proof for a fake attempt (for fake-attempt at least one of
                proof_audio or proof_image is required). Must be a publicly reachable JPEG or PNG URL; it is checked whenever
                sent.
            proof_audio (str | Unset): URL of the audio proof for a fake attempt (for fake-attempt at least one of
                proof_audio or proof_image is required). Must be a publicly reachable URL serving an audio file (mp3 or wav) of
                at most 5 MB; it is checked whenever sent.
     """

    action: SubmitNdrActionBodyAction
    comments: str
    phone: str | Unset = UNSET
    deferred_date: datetime.date | Unset = UNSET
    address1: str | Unset = UNSET
    address2: str | Unset = UNSET
    remarks: str | Unset = UNSET
    proof_image: str | Unset = UNSET
    proof_audio: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        action: str = self.action

        comments = self.comments

        phone = self.phone

        deferred_date: str | Unset = UNSET
        if not isinstance(self.deferred_date, Unset):
            deferred_date = self.deferred_date.isoformat()

        address1 = self.address1

        address2 = self.address2

        remarks = self.remarks

        proof_image = self.proof_image

        proof_audio = self.proof_audio


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "action": action,
            "comments": comments,
        })
        if phone is not UNSET:
            field_dict["phone"] = phone
        if deferred_date is not UNSET:
            field_dict["deferred_date"] = deferred_date
        if address1 is not UNSET:
            field_dict["address1"] = address1
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if remarks is not UNSET:
            field_dict["remarks"] = remarks
        if proof_image is not UNSET:
            field_dict["proof_image"] = proof_image
        if proof_audio is not UNSET:
            field_dict["proof_audio"] = proof_audio

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = check_submit_ndr_action_body_action(d.pop("action"))




        comments = d.pop("comments")

        phone = d.pop("phone", UNSET)

        _deferred_date = d.pop("deferred_date", UNSET)
        deferred_date: datetime.date | Unset
        if isinstance(_deferred_date,  Unset):
            deferred_date = UNSET
        else:
            deferred_date = datetime.date.fromisoformat(_deferred_date)




        address1 = d.pop("address1", UNSET)

        address2 = d.pop("address2", UNSET)

        remarks = d.pop("remarks", UNSET)

        proof_image = d.pop("proof_image", UNSET)

        proof_audio = d.pop("proof_audio", UNSET)

        submit_ndr_action_body = cls(
            action=action,
            comments=comments,
            phone=phone,
            deferred_date=deferred_date,
            address1=address1,
            address2=address2,
            remarks=remarks,
            proof_image=proof_image,
            proof_audio=proof_audio,
        )


        submit_ndr_action_body.additional_properties = d
        return submit_ndr_action_body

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
