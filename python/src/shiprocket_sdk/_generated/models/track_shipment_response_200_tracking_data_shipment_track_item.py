from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_shipment_response_200_tracking_data_shipment_track_item_courier_agent_details_type_0 import TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0





T = TypeVar("T", bound="TrackShipmentResponse200TrackingDataShipmentTrackItem")



@_attrs_define
class TrackShipmentResponse200TrackingDataShipmentTrackItem:
    """ 
        Attributes:
            id (int | Unset):
            awb_code (str | Unset):
            courier_company_id (int | Unset):
            shipment_id (int | Unset):
            order_id (int | Unset):
            pickup_date (None | str | Unset):
            delivered_date (None | str | Unset):
            weight (float | str | Unset):
            packages (int | Unset):
            current_status (str | Unset): Shipment status label. It comes from a different label list than `shipment_status`
                and `sr-status-label`: often mixed case (for example `Delivered`, `Canceled`), and for in-transit and
                undelivered shipments a `-<sub status>` suffix can follow (for example `In Transit-AT SOURCE HUB`). Empty for a
                few statuses. Compare `shipment_status` rather than this label; see [Tracking statuses](/guides/tracking-
                statuses/).
            delivered_to (str | Unset):
            destination (str | Unset):
            consignee_name (str | Unset): Blank unless the caller's company owns the shipment (PII gating).
            origin (str | Unset):
            courier_agent_details (None | TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0 |
                Unset): Rider details; values blanked when the shipment is not on your account. Null when no rider details have
                been recorded.
            edd (str | Unset): Real-time estimated delivery date; null when unavailable or when the shipment is delivered.
            service (str | Unset):
            shipment_type (str | Unset):
            description (str | Unset):
            consignee_address (str | Unset):
            contact_info (str | Unset):
            courier_name (str | Unset):
            pod (str | Unset): 'Available' or 'Not Available'.
            pod_status (str | Unset): 'OTP Based delivery' when the delivery was verified by OTP, otherwise the POD image
                link (may be empty).
            rto_delivered_date (str | Unset): RTO delivered timestamp or 'NA'.
            created_at (str | Unset):
            updated_at (str | Unset):
            current_status_id (float | Unset): Numeric code of the status the shipment is in now. Returned by the tracking
                service; absent or empty when the courier has not supplied the data.
            return_awb_code (str | Unset): AWB of the return leg, once the shipment is being returned. Returned by the
                tracking service; absent or empty when the courier has not supplied the data.
            updated_time_stamp (str | Unset): When the tracking record was last updated. Returned by the tracking service;
                absent or empty when the courier has not supplied the data.
     """

    id: int | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    order_id: int | Unset = UNSET
    pickup_date: None | str | Unset = UNSET
    delivered_date: None | str | Unset = UNSET
    weight: float | str | Unset = UNSET
    packages: int | Unset = UNSET
    current_status: str | Unset = UNSET
    delivered_to: str | Unset = UNSET
    destination: str | Unset = UNSET
    consignee_name: str | Unset = UNSET
    origin: str | Unset = UNSET
    courier_agent_details: None | TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0 | Unset = UNSET
    edd: str | Unset = UNSET
    service: str | Unset = UNSET
    shipment_type: str | Unset = UNSET
    description: str | Unset = UNSET
    consignee_address: str | Unset = UNSET
    contact_info: str | Unset = UNSET
    courier_name: str | Unset = UNSET
    pod: str | Unset = UNSET
    pod_status: str | Unset = UNSET
    rto_delivered_date: str | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    current_status_id: float | Unset = UNSET
    return_awb_code: str | Unset = UNSET
    updated_time_stamp: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_shipment_response_200_tracking_data_shipment_track_item_courier_agent_details_type_0 import TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0 # noqa: PLC0415
        id = self.id

        awb_code = self.awb_code

        courier_company_id = self.courier_company_id

        shipment_id = self.shipment_id

        order_id = self.order_id

        pickup_date: None | str | Unset
        if isinstance(self.pickup_date, Unset):
            pickup_date = UNSET
        else:
            pickup_date = self.pickup_date

        delivered_date: None | str | Unset
        if isinstance(self.delivered_date, Unset):
            delivered_date = UNSET
        else:
            delivered_date = self.delivered_date

        weight: float | str | Unset
        if isinstance(self.weight, Unset):
            weight = UNSET
        else:
            weight = self.weight

        packages = self.packages

        current_status = self.current_status

        delivered_to = self.delivered_to

        destination = self.destination

        consignee_name = self.consignee_name

        origin = self.origin

        courier_agent_details: dict[str, Any] | None | Unset
        if isinstance(self.courier_agent_details, Unset):
            courier_agent_details = UNSET
        elif isinstance(self.courier_agent_details, TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0):
            courier_agent_details = self.courier_agent_details.to_dict()
        else:
            courier_agent_details = self.courier_agent_details

        edd = self.edd

        service = self.service

        shipment_type = self.shipment_type

        description = self.description

        consignee_address = self.consignee_address

        contact_info = self.contact_info

        courier_name = self.courier_name

        pod = self.pod

        pod_status = self.pod_status

        rto_delivered_date = self.rto_delivered_date

        created_at = self.created_at

        updated_at = self.updated_at

        current_status_id = self.current_status_id

        return_awb_code = self.return_awb_code

        updated_time_stamp = self.updated_time_stamp


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if pickup_date is not UNSET:
            field_dict["pickup_date"] = pickup_date
        if delivered_date is not UNSET:
            field_dict["delivered_date"] = delivered_date
        if weight is not UNSET:
            field_dict["weight"] = weight
        if packages is not UNSET:
            field_dict["packages"] = packages
        if current_status is not UNSET:
            field_dict["current_status"] = current_status
        if delivered_to is not UNSET:
            field_dict["delivered_to"] = delivered_to
        if destination is not UNSET:
            field_dict["destination"] = destination
        if consignee_name is not UNSET:
            field_dict["consignee_name"] = consignee_name
        if origin is not UNSET:
            field_dict["origin"] = origin
        if courier_agent_details is not UNSET:
            field_dict["courier_agent_details"] = courier_agent_details
        if edd is not UNSET:
            field_dict["edd"] = edd
        if service is not UNSET:
            field_dict["service"] = service
        if shipment_type is not UNSET:
            field_dict["shipment_type"] = shipment_type
        if description is not UNSET:
            field_dict["description"] = description
        if consignee_address is not UNSET:
            field_dict["consignee_address"] = consignee_address
        if contact_info is not UNSET:
            field_dict["contact_info"] = contact_info
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if pod is not UNSET:
            field_dict["pod"] = pod
        if pod_status is not UNSET:
            field_dict["pod_status"] = pod_status
        if rto_delivered_date is not UNSET:
            field_dict["rto_delivered_date"] = rto_delivered_date
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if current_status_id is not UNSET:
            field_dict["current_status_id"] = current_status_id
        if return_awb_code is not UNSET:
            field_dict["return_awb_code"] = return_awb_code
        if updated_time_stamp is not UNSET:
            field_dict["updated_time_stamp"] = updated_time_stamp

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.track_shipment_response_200_tracking_data_shipment_track_item_courier_agent_details_type_0 import TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0 # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        courier_company_id = d.pop("courier_company_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        order_id = d.pop("order_id", UNSET)

        def _parse_pickup_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pickup_date = _parse_pickup_date(d.pop("pickup_date", UNSET))


        def _parse_delivered_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivered_date = _parse_delivered_date(d.pop("delivered_date", UNSET))


        def _parse_weight(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        weight = _parse_weight(d.pop("weight", UNSET))


        packages = d.pop("packages", UNSET)

        current_status = d.pop("current_status", UNSET)

        delivered_to = d.pop("delivered_to", UNSET)

        destination = d.pop("destination", UNSET)

        consignee_name = d.pop("consignee_name", UNSET)

        origin = d.pop("origin", UNSET)

        def _parse_courier_agent_details(data: object) -> None | TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                courier_agent_details_type_0 = TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0.from_dict(data)



                return courier_agent_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TrackShipmentResponse200TrackingDataShipmentTrackItemCourierAgentDetailsType0 | Unset, data)

        courier_agent_details = _parse_courier_agent_details(d.pop("courier_agent_details", UNSET))


        edd = d.pop("edd", UNSET)

        service = d.pop("service", UNSET)

        shipment_type = d.pop("shipment_type", UNSET)

        description = d.pop("description", UNSET)

        consignee_address = d.pop("consignee_address", UNSET)

        contact_info = d.pop("contact_info", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        pod = d.pop("pod", UNSET)

        pod_status = d.pop("pod_status", UNSET)

        rto_delivered_date = d.pop("rto_delivered_date", UNSET)

        created_at = d.pop("created_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        current_status_id = d.pop("current_status_id", UNSET)

        return_awb_code = d.pop("return_awb_code", UNSET)

        updated_time_stamp = d.pop("updated_time_stamp", UNSET)

        track_shipment_response_200_tracking_data_shipment_track_item = cls(
            id=id,
            awb_code=awb_code,
            courier_company_id=courier_company_id,
            shipment_id=shipment_id,
            order_id=order_id,
            pickup_date=pickup_date,
            delivered_date=delivered_date,
            weight=weight,
            packages=packages,
            current_status=current_status,
            delivered_to=delivered_to,
            destination=destination,
            consignee_name=consignee_name,
            origin=origin,
            courier_agent_details=courier_agent_details,
            edd=edd,
            service=service,
            shipment_type=shipment_type,
            description=description,
            consignee_address=consignee_address,
            contact_info=contact_info,
            courier_name=courier_name,
            pod=pod,
            pod_status=pod_status,
            rto_delivered_date=rto_delivered_date,
            created_at=created_at,
            updated_at=updated_at,
            current_status_id=current_status_id,
            return_awb_code=return_awb_code,
            updated_time_stamp=updated_time_stamp,
        )


        track_shipment_response_200_tracking_data_shipment_track_item.additional_properties = d
        return track_shipment_response_200_tracking_data_shipment_track_item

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
