from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.tracking_webhook_is_return import check_tracking_webhook_is_return
from ..models.tracking_webhook_is_return import TrackingWebhookIsReturn
from ..models.tracking_webhook_pod import check_tracking_webhook_pod
from ..models.tracking_webhook_pod import TrackingWebhookPod
from typing import cast

if TYPE_CHECKING:
  from ..models.tracking_webhook_scan import TrackingWebhookScan





T = TypeVar("T", bound="TrackingWebhook")



@_attrs_define
class TrackingWebhook:
    """ The body of a tracking webhook. Every field below is always present; a field with no value holds its empty value
    (`""`, `0` or `null`). Some shipments carry extra fields on top of these (for example hyperlocal rider details), so
    ignore any field you do not recognise rather than rejecting the request.

        Attributes:
            awb (str): AWB number of the shipment.
            courier_name (str): Name of the courier carrying the shipment.
            current_status (str): Order status label, for example `IN TRANSIT`. See [Order status vs shipment
                status](/guides/order-lifecycle/#order-status-vs-shipment-status).
            current_status_id (int): Numeric ID of `current_status`.
            shipment_status (str): Shipment status label. See [Tracking statuses](/guides/tracking-statuses/).
            shipment_status_id (int): Numeric ID of `shipment_status`: a shipment status, not the order status in
                `current_status_id`.
            return_awb_code (str): Return AWB number, when the shipment is coming back to you (RTO) and the courier issued a
                separate return AWB. Otherwise `""`.
            current_timestamp (str): When Shiprocket sent this webhook, as `DD MM YYYY HH:MM:SS` (for example `23 05 2023
                11:43:52`). Note the format differs from the other dates.
            order_id (str): Your order ID: the `order_id` you sent when you created the order, or the order ID from your
                sales channel.
            sr_order_id (int): Shiprocket's order ID.
            pickup_address_id (int | None): ID of the pickup address the shipment is picked up from.
            charge_info (None | str): Charge details for the shipment, as a JSON-encoded string. Its inner keys are not
                documented here.
            awb_assigned_date (None | str): When the AWB was assigned, as `YYYY-MM-DD HH:MM:SS`.
            pickup_scheduled_date (None | str): When pickup was scheduled, as `YYYY-MM-DD HH:MM:SS`.
            etd (str): Estimated delivery date and time, as `YYYY-MM-DD HH:MM:SS`. Can be blank when no estimate is
                available.
            pickup_exception_reason (str): Why the latest pickup attempt failed, or `""`.
            pick_exception_reason_code (str): Code for `pickup_exception_reason`, or `""`.
            undelivered_reason (str): Why the latest delivery attempt failed (NDR reason), or `""`. Read it together with
                the [NDR workflow](/guides/ndr-workflow/).
            undelivered_reason_code (str): Code for `undelivered_reason`, or `""`.
            delivery_attempt_count (int): Number of delivery attempts recorded for the latest NDR. `0` when there is none.
            pickup_attempt_count (int): Number of pickup attempts recorded for the latest pickup exception. `0` when there
                is none.
            qc_image (str): Link to the quality-check image for a return, or `""`.
            qc_failure_reason (str): Why a return failed quality check, or `""`.
            scans (list[TrackingWebhookScan] | None): Courier scans for the shipment. Some updates carry no scans: for
                example, a pickup-scheduled update sends an empty array and some cancellation updates send `null`.
            date (str): Date of the most recent scan whose `sr-status` matches `shipment_status_id`, or `""` if no scan
                matches.
            is_return (TrackingWebhookIsReturn): `1` for a return (reverse) order, `0` for a forward order.
            channel_id (int | str): ID of the sales channel the order belongs to, or `""` if there is none.
            pod_status (str): Proof of delivery: a link to the POD image when the courier has provided one, `OTP Based
                Delivery` when your account uses OTP-verified delivery, otherwise `""`.
            pod (TrackingWebhookPod): `Available` when `pod_status` holds a link or `OTP Based Delivery`, otherwise `Not
                Available`.
            delivered_date (str): When the shipment was delivered, as `YYYY-MM-DD HH:MM:SS`, or `""` if it is not delivered
                yet.
            shipping_method (str): Shipping method of the order.
     """

    awb: str
    courier_name: str
    current_status: str
    current_status_id: int
    shipment_status: str
    shipment_status_id: int
    return_awb_code: str
    current_timestamp: str
    order_id: str
    sr_order_id: int
    pickup_address_id: int | None
    charge_info: None | str
    awb_assigned_date: None | str
    pickup_scheduled_date: None | str
    etd: str
    pickup_exception_reason: str
    pick_exception_reason_code: str
    undelivered_reason: str
    undelivered_reason_code: str
    delivery_attempt_count: int
    pickup_attempt_count: int
    qc_image: str
    qc_failure_reason: str
    scans: list[TrackingWebhookScan] | None
    date: str
    is_return: TrackingWebhookIsReturn
    channel_id: int | str
    pod_status: str
    pod: TrackingWebhookPod
    delivered_date: str
    shipping_method: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.tracking_webhook_scan import TrackingWebhookScan # noqa: PLC0415
        awb = self.awb

        courier_name = self.courier_name

        current_status = self.current_status

        current_status_id = self.current_status_id

        shipment_status = self.shipment_status

        shipment_status_id = self.shipment_status_id

        return_awb_code = self.return_awb_code

        current_timestamp = self.current_timestamp

        order_id = self.order_id

        sr_order_id = self.sr_order_id

        pickup_address_id: int | None
        pickup_address_id = self.pickup_address_id

        charge_info: None | str
        charge_info = self.charge_info

        awb_assigned_date: None | str
        awb_assigned_date = self.awb_assigned_date

        pickup_scheduled_date: None | str
        pickup_scheduled_date = self.pickup_scheduled_date

        etd = self.etd

        pickup_exception_reason = self.pickup_exception_reason

        pick_exception_reason_code = self.pick_exception_reason_code

        undelivered_reason = self.undelivered_reason

        undelivered_reason_code = self.undelivered_reason_code

        delivery_attempt_count = self.delivery_attempt_count

        pickup_attempt_count = self.pickup_attempt_count

        qc_image = self.qc_image

        qc_failure_reason = self.qc_failure_reason

        scans: list[dict[str, Any]] | None
        if isinstance(self.scans, list):
            scans = []
            for scans_type_0_item_data in self.scans:
                scans_type_0_item = scans_type_0_item_data.to_dict()
                scans.append(scans_type_0_item)


        else:
            scans = self.scans

        date = self.date

        is_return: int = self.is_return

        channel_id: int | str
        channel_id = self.channel_id

        pod_status = self.pod_status

        pod: str = self.pod

        delivered_date = self.delivered_date

        shipping_method = self.shipping_method


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "awb": awb,
            "courier_name": courier_name,
            "current_status": current_status,
            "current_status_id": current_status_id,
            "shipment_status": shipment_status,
            "shipment_status_id": shipment_status_id,
            "return_awb_code": return_awb_code,
            "current_timestamp": current_timestamp,
            "order_id": order_id,
            "sr_order_id": sr_order_id,
            "pickup_address_id": pickup_address_id,
            "charge_info": charge_info,
            "awb_assigned_date": awb_assigned_date,
            "pickup_scheduled_date": pickup_scheduled_date,
            "etd": etd,
            "pickup_exception_reason": pickup_exception_reason,
            "pick_exception_reason_code": pick_exception_reason_code,
            "undelivered_reason": undelivered_reason,
            "undelivered_reason_code": undelivered_reason_code,
            "delivery_attempt_count": delivery_attempt_count,
            "pickup_attempt_count": pickup_attempt_count,
            "qc_image": qc_image,
            "qc_failure_reason": qc_failure_reason,
            "scans": scans,
            "date": date,
            "is_return": is_return,
            "channel_id": channel_id,
            "pod_status": pod_status,
            "pod": pod,
            "delivered_date": delivered_date,
            "shipping_method": shipping_method,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tracking_webhook_scan import TrackingWebhookScan # noqa: PLC0415
        d = dict(src_dict)
        awb = d.pop("awb")

        courier_name = d.pop("courier_name")

        current_status = d.pop("current_status")

        current_status_id = d.pop("current_status_id")

        shipment_status = d.pop("shipment_status")

        shipment_status_id = d.pop("shipment_status_id")

        return_awb_code = d.pop("return_awb_code")

        current_timestamp = d.pop("current_timestamp")

        order_id = d.pop("order_id")

        sr_order_id = d.pop("sr_order_id")

        def _parse_pickup_address_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        pickup_address_id = _parse_pickup_address_id(d.pop("pickup_address_id"))


        def _parse_charge_info(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        charge_info = _parse_charge_info(d.pop("charge_info"))


        def _parse_awb_assigned_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        awb_assigned_date = _parse_awb_assigned_date(d.pop("awb_assigned_date"))


        def _parse_pickup_scheduled_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pickup_scheduled_date = _parse_pickup_scheduled_date(d.pop("pickup_scheduled_date"))


        etd = d.pop("etd")

        pickup_exception_reason = d.pop("pickup_exception_reason")

        pick_exception_reason_code = d.pop("pick_exception_reason_code")

        undelivered_reason = d.pop("undelivered_reason")

        undelivered_reason_code = d.pop("undelivered_reason_code")

        delivery_attempt_count = d.pop("delivery_attempt_count")

        pickup_attempt_count = d.pop("pickup_attempt_count")

        qc_image = d.pop("qc_image")

        qc_failure_reason = d.pop("qc_failure_reason")

        def _parse_scans(data: object) -> list[TrackingWebhookScan] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scans_type_0 = []
                _scans_type_0 = data
                for scans_type_0_item_data in (_scans_type_0):
                    scans_type_0_item = TrackingWebhookScan.from_dict(scans_type_0_item_data)



                    scans_type_0.append(scans_type_0_item)

                return scans_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TrackingWebhookScan] | None, data)

        scans = _parse_scans(d.pop("scans"))


        date = d.pop("date")

        is_return = check_tracking_webhook_is_return(d.pop("is_return"))




        def _parse_channel_id(data: object) -> int | str:
            return cast(int | str, data)

        channel_id = _parse_channel_id(d.pop("channel_id"))


        pod_status = d.pop("pod_status")

        pod = check_tracking_webhook_pod(d.pop("pod"))




        delivered_date = d.pop("delivered_date")

        shipping_method = d.pop("shipping_method")

        tracking_webhook = cls(
            awb=awb,
            courier_name=courier_name,
            current_status=current_status,
            current_status_id=current_status_id,
            shipment_status=shipment_status,
            shipment_status_id=shipment_status_id,
            return_awb_code=return_awb_code,
            current_timestamp=current_timestamp,
            order_id=order_id,
            sr_order_id=sr_order_id,
            pickup_address_id=pickup_address_id,
            charge_info=charge_info,
            awb_assigned_date=awb_assigned_date,
            pickup_scheduled_date=pickup_scheduled_date,
            etd=etd,
            pickup_exception_reason=pickup_exception_reason,
            pick_exception_reason_code=pick_exception_reason_code,
            undelivered_reason=undelivered_reason,
            undelivered_reason_code=undelivered_reason_code,
            delivery_attempt_count=delivery_attempt_count,
            pickup_attempt_count=pickup_attempt_count,
            qc_image=qc_image,
            qc_failure_reason=qc_failure_reason,
            scans=scans,
            date=date,
            is_return=is_return,
            channel_id=channel_id,
            pod_status=pod_status,
            pod=pod,
            delivered_date=delivered_date,
            shipping_method=shipping_method,
        )


        tracking_webhook.additional_properties = d
        return tracking_webhook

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
