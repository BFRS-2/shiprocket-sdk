from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.order_export_request_action import check_order_export_request_action
from ..models.order_export_request_action import OrderExportRequestAction
from ..models.order_export_request_date_type import check_order_export_request_date_type
from ..models.order_export_request_date_type import OrderExportRequestDateType
from ..models.order_export_request_filter_on import check_order_export_request_filter_on
from ..models.order_export_request_filter_on import OrderExportRequestFilterOn
from ..models.order_export_request_is_return import check_order_export_request_is_return
from ..models.order_export_request_is_return import OrderExportRequestIsReturn
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="OrderExportRequest")



@_attrs_define
class OrderExportRequest:
    """ 
        Attributes:
            action (OrderExportRequestAction | Unset): Orders tab being exported; decides the report type and which
                reporting store serves it. Always send it.
            is_return (OrderExportRequestIsReturn | Unset): When 1, the report type is 'returns' instead of 'orders'.
            is_exchange (bool | Unset): Send the key (any value) to export exchange orders; the value itself is not read.
            is_international (str | Unset): Optional flag marking the export as one of international orders.
            source (str | Unset): Origin of the export request. 'sr_engage' switches the report source to SRENGAGE and
                chooses the engage-specific report type.
            status (list[int] | Unset): Order/shipment status filter. If the first element is the DELIVERED shipment status,
                the report sub-type becomes 'delivered'.
            from_ (datetime.date | Unset): Defaults to one month ago. A from-date older than the live reporting window is
                served from the archive, which takes longer.
            to (datetime.date | Unset): End of the date range. Defaults to now; on the report-service path a future date is
                clamped to today.
            date_type (OrderExportRequestDateType | Unset): Which date the from/to range applies to.
            per_page (int | Unset): Not used to page the report; it is only passed along when counting the matching orders.
                The export itself is scheduled from that count and the date span. Default: 15.
            delivery_country (str | Unset): Comma-separated country IDs; converted to ISO-2 codes for the report service.
            order_id (list[int] | Unset): Shiprocket order IDs to restrict the export to; resolved to channel_order_id
                values for the report service.
            order_ids (str | Unset): Comma-separated order IDs forwarded to the report service when order_id is not
                provided.
            channel_order_ids (str | Unset): Comma-separated channel order IDs forwarded to the report service when
                order_id/order_ids are not provided.
            pickup_address_id (str | Unset): Filter exports to a specific pickup address.
            channel_id (str | Unset): Filter exports to a specific sales channel.
            courier_id (str | Unset): Filter exports to a specific courier partner.
            sub_tab (str | Unset): Sub-tab discriminator passed through to the report payload.
            label_downloaded (str | Unset): Filter on whether a shipping label has been downloaded.
            payment_method (str | Unset): Payment method filter, e.g. `cod` or `prepaid`.
            filter_on (OrderExportRequestFilterOn | Unset): `order` or `awb`: what the export search list refers to.
     """

    action: OrderExportRequestAction | Unset = UNSET
    is_return: OrderExportRequestIsReturn | Unset = UNSET
    is_exchange: bool | Unset = UNSET
    is_international: str | Unset = UNSET
    source: str | Unset = UNSET
    status: list[int] | Unset = UNSET
    from_: datetime.date | Unset = UNSET
    to: datetime.date | Unset = UNSET
    date_type: OrderExportRequestDateType | Unset = UNSET
    per_page: int | Unset = 15
    delivery_country: str | Unset = UNSET
    order_id: list[int] | Unset = UNSET
    order_ids: str | Unset = UNSET
    channel_order_ids: str | Unset = UNSET
    pickup_address_id: str | Unset = UNSET
    channel_id: str | Unset = UNSET
    courier_id: str | Unset = UNSET
    sub_tab: str | Unset = UNSET
    label_downloaded: str | Unset = UNSET
    payment_method: str | Unset = UNSET
    filter_on: OrderExportRequestFilterOn | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        is_return: int | Unset = UNSET
        if not isinstance(self.is_return, Unset):
            is_return = self.is_return


        is_exchange = self.is_exchange

        is_international = self.is_international

        source = self.source

        status: list[int] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status



        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        date_type: str | Unset = UNSET
        if not isinstance(self.date_type, Unset):
            date_type = self.date_type


        per_page = self.per_page

        delivery_country = self.delivery_country

        order_id: list[int] | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = self.order_id



        order_ids = self.order_ids

        channel_order_ids = self.channel_order_ids

        pickup_address_id = self.pickup_address_id

        channel_id = self.channel_id

        courier_id = self.courier_id

        sub_tab = self.sub_tab

        label_downloaded = self.label_downloaded

        payment_method = self.payment_method

        filter_on: str | Unset = UNSET
        if not isinstance(self.filter_on, Unset):
            filter_on = self.filter_on



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if action is not UNSET:
            field_dict["action"] = action
        if is_return is not UNSET:
            field_dict["is_return"] = is_return
        if is_exchange is not UNSET:
            field_dict["is_exchange"] = is_exchange
        if is_international is not UNSET:
            field_dict["is_international"] = is_international
        if source is not UNSET:
            field_dict["source"] = source
        if status is not UNSET:
            field_dict["status"] = status
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if date_type is not UNSET:
            field_dict["date_type"] = date_type
        if per_page is not UNSET:
            field_dict["per_page"] = per_page
        if delivery_country is not UNSET:
            field_dict["delivery_country"] = delivery_country
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if order_ids is not UNSET:
            field_dict["order_ids"] = order_ids
        if channel_order_ids is not UNSET:
            field_dict["channel_order_ids"] = channel_order_ids
        if pickup_address_id is not UNSET:
            field_dict["pickup_address_id"] = pickup_address_id
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if courier_id is not UNSET:
            field_dict["courier_id"] = courier_id
        if sub_tab is not UNSET:
            field_dict["sub_tab"] = sub_tab
        if label_downloaded is not UNSET:
            field_dict["label_downloaded"] = label_downloaded
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if filter_on is not UNSET:
            field_dict["filter_on"] = filter_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: OrderExportRequestAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_order_export_request_action(_action)




        _is_return = d.pop("is_return", UNSET)
        is_return: OrderExportRequestIsReturn | Unset
        if isinstance(_is_return,  Unset):
            is_return = UNSET
        else:
            is_return = check_order_export_request_is_return(_is_return)




        is_exchange = d.pop("is_exchange", UNSET)

        is_international = d.pop("is_international", UNSET)

        source = d.pop("source", UNSET)

        status = cast(list[int], d.pop("status", UNSET))


        _from_ = d.pop("from", UNSET)
        from_: datetime.date | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = datetime.date.fromisoformat(_from_)




        _to = d.pop("to", UNSET)
        to: datetime.date | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = datetime.date.fromisoformat(_to)




        _date_type = d.pop("date_type", UNSET)
        date_type: OrderExportRequestDateType | Unset
        if isinstance(_date_type,  Unset):
            date_type = UNSET
        else:
            date_type = check_order_export_request_date_type(_date_type)




        per_page = d.pop("per_page", UNSET)

        delivery_country = d.pop("delivery_country", UNSET)

        order_id = cast(list[int], d.pop("order_id", UNSET))


        order_ids = d.pop("order_ids", UNSET)

        channel_order_ids = d.pop("channel_order_ids", UNSET)

        pickup_address_id = d.pop("pickup_address_id", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        courier_id = d.pop("courier_id", UNSET)

        sub_tab = d.pop("sub_tab", UNSET)

        label_downloaded = d.pop("label_downloaded", UNSET)

        payment_method = d.pop("payment_method", UNSET)

        _filter_on = d.pop("filter_on", UNSET)
        filter_on: OrderExportRequestFilterOn | Unset
        if isinstance(_filter_on,  Unset):
            filter_on = UNSET
        else:
            filter_on = check_order_export_request_filter_on(_filter_on)




        order_export_request = cls(
            action=action,
            is_return=is_return,
            is_exchange=is_exchange,
            is_international=is_international,
            source=source,
            status=status,
            from_=from_,
            to=to,
            date_type=date_type,
            per_page=per_page,
            delivery_country=delivery_country,
            order_id=order_id,
            order_ids=order_ids,
            channel_order_ids=channel_order_ids,
            pickup_address_id=pickup_address_id,
            channel_id=channel_id,
            courier_id=courier_id,
            sub_tab=sub_tab,
            label_downloaded=label_downloaded,
            payment_method=payment_method,
            filter_on=filter_on,
        )


        order_export_request.additional_properties = d
        return order_export_request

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
