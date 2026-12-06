from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cancel_orders_body_cancel_on_channel import CancelOrdersBodyCancelOnChannel
from ..models.cancel_orders_body_cancel_on_channel import check_cancel_orders_body_cancel_on_channel
from ..models.cancel_orders_body_is_partial_cancel import CancelOrdersBodyIsPartialCancel
from ..models.cancel_orders_body_is_partial_cancel import check_cancel_orders_body_is_partial_cancel
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CancelOrdersBody")



@_attrs_define
class CancelOrdersBody:
    """ 
        Attributes:
            ids (list[int]): Shiprocket order ids to cancel. Must be an array when sent (any other value answers 422). One
                id is cancelled immediately; more than one are cancelled in the background, capped at the first 500. Can also be
                filled in for you from `awb_codes` or `channel_order_ids`.
            order_id (int | Unset): Presence check only: when empty together with tab_type='new', every new order matching
                your filters is cancelled in the background. It never selects the order to cancel; use `ids`.
            tab_type (str | Unset): When 'new' and order_id is empty, the orders matching your `from`/`to` date range (or
                `search`) are cancelled in the background and the API returns immediately with a 200.
            channel_order_ids (list[str] | Unset): Channel order ids; resolved to Shiprocket order ids for your account and
                merged into ids (entries longer than 100 characters are dropped). Ids that match nothing are ignored.
            awbs (list[str] | Unset): AWB codes. When ids is otherwise empty, this list drives the courier-side cancellation
                flow.
            awb_codes (list[str] | Unset): AWB codes; resolved to their order ids, which then replace `ids`.
            cancel_on_channel (CancelOrdersBodyCancelOnChannel | Unset): When 1, also request cancellation on the source
                sales channel, including for orders that are already labelled or manifested.
            is_partial_cancel (CancelOrdersBodyIsPartialCancel | Unset): Set to 1 to mark the cancellation as partial; omit
                or 0 for a normal cancellation.
            source (str | Unset): Request origin platform.
            reason (str | Unset): Cancellation reason; passed on when cancelling manifested shipments and hyperlocal
                shipments with a rider assigned, and shown in the order's activity log.
            reason_id (int | Unset): Cancellation reason id used for hyperlocal (quick) orders when a rider is already
                assigned.
            cancellation_reason_id (int | Unset): Cancellation reason id forwarded to the manifested-cancel call.
            user_reason (str | Unset): Your own reason for cancelling; shown in the order's activity log.
     """

    ids: list[int]
    order_id: int | Unset = UNSET
    tab_type: str | Unset = UNSET
    channel_order_ids: list[str] | Unset = UNSET
    awbs: list[str] | Unset = UNSET
    awb_codes: list[str] | Unset = UNSET
    cancel_on_channel: CancelOrdersBodyCancelOnChannel | Unset = UNSET
    is_partial_cancel: CancelOrdersBodyIsPartialCancel | Unset = UNSET
    source: str | Unset = UNSET
    reason: str | Unset = UNSET
    reason_id: int | Unset = UNSET
    cancellation_reason_id: int | Unset = UNSET
    user_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ids = self.ids



        order_id = self.order_id

        tab_type = self.tab_type

        channel_order_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_order_ids, Unset):
            channel_order_ids = self.channel_order_ids



        awbs: list[str] | Unset = UNSET
        if not isinstance(self.awbs, Unset):
            awbs = self.awbs



        awb_codes: list[str] | Unset = UNSET
        if not isinstance(self.awb_codes, Unset):
            awb_codes = self.awb_codes



        cancel_on_channel: int | Unset = UNSET
        if not isinstance(self.cancel_on_channel, Unset):
            cancel_on_channel = self.cancel_on_channel


        is_partial_cancel: int | Unset = UNSET
        if not isinstance(self.is_partial_cancel, Unset):
            is_partial_cancel = self.is_partial_cancel


        source = self.source

        reason = self.reason

        reason_id = self.reason_id

        cancellation_reason_id = self.cancellation_reason_id

        user_reason = self.user_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ids": ids,
        })
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if tab_type is not UNSET:
            field_dict["tab_type"] = tab_type
        if channel_order_ids is not UNSET:
            field_dict["channel_order_ids"] = channel_order_ids
        if awbs is not UNSET:
            field_dict["awbs"] = awbs
        if awb_codes is not UNSET:
            field_dict["awb_codes"] = awb_codes
        if cancel_on_channel is not UNSET:
            field_dict["cancel_on_channel"] = cancel_on_channel
        if is_partial_cancel is not UNSET:
            field_dict["is_partial_cancel"] = is_partial_cancel
        if source is not UNSET:
            field_dict["source"] = source
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_id is not UNSET:
            field_dict["reason_id"] = reason_id
        if cancellation_reason_id is not UNSET:
            field_dict["cancellation_reason_id"] = cancellation_reason_id
        if user_reason is not UNSET:
            field_dict["user_reason"] = user_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ids = cast(list[int], d.pop("ids"))


        order_id = d.pop("order_id", UNSET)

        tab_type = d.pop("tab_type", UNSET)

        channel_order_ids = cast(list[str], d.pop("channel_order_ids", UNSET))


        awbs = cast(list[str], d.pop("awbs", UNSET))


        awb_codes = cast(list[str], d.pop("awb_codes", UNSET))


        _cancel_on_channel = d.pop("cancel_on_channel", UNSET)
        cancel_on_channel: CancelOrdersBodyCancelOnChannel | Unset
        if isinstance(_cancel_on_channel,  Unset):
            cancel_on_channel = UNSET
        else:
            cancel_on_channel = check_cancel_orders_body_cancel_on_channel(_cancel_on_channel)




        _is_partial_cancel = d.pop("is_partial_cancel", UNSET)
        is_partial_cancel: CancelOrdersBodyIsPartialCancel | Unset
        if isinstance(_is_partial_cancel,  Unset):
            is_partial_cancel = UNSET
        else:
            is_partial_cancel = check_cancel_orders_body_is_partial_cancel(_is_partial_cancel)




        source = d.pop("source", UNSET)

        reason = d.pop("reason", UNSET)

        reason_id = d.pop("reason_id", UNSET)

        cancellation_reason_id = d.pop("cancellation_reason_id", UNSET)

        user_reason = d.pop("user_reason", UNSET)

        cancel_orders_body = cls(
            ids=ids,
            order_id=order_id,
            tab_type=tab_type,
            channel_order_ids=channel_order_ids,
            awbs=awbs,
            awb_codes=awb_codes,
            cancel_on_channel=cancel_on_channel,
            is_partial_cancel=is_partial_cancel,
            source=source,
            reason=reason,
            reason_id=reason_id,
            cancellation_reason_id=cancellation_reason_id,
            user_reason=user_reason,
        )


        cancel_orders_body.additional_properties = d
        return cancel_orders_body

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
