from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.track_shipment_response_200_tracking_data_track_status import check_track_shipment_response_200_tracking_data_track_status
from ..models.track_shipment_response_200_tracking_data_track_status import TrackShipmentResponse200TrackingDataTrackStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_shipment_response_200_tracking_data_ndr import TrackShipmentResponse200TrackingDataNdr
  from ..models.track_shipment_response_200_tracking_data_npr import TrackShipmentResponse200TrackingDataNpr
  from ..models.track_shipment_response_200_tracking_data_qc_response_type_0 import TrackShipmentResponse200TrackingDataQcResponseType0
  from ..models.track_shipment_response_200_tracking_data_shipment_track_activities_item import TrackShipmentResponse200TrackingDataShipmentTrackActivitiesItem
  from ..models.track_shipment_response_200_tracking_data_shipment_track_item import TrackShipmentResponse200TrackingDataShipmentTrackItem





T = TypeVar("T", bound="TrackShipmentResponse200TrackingData")



@_attrs_define
class TrackShipmentResponse200TrackingData:
    """ 
        Attributes:
            track_status (TrackShipmentResponse200TrackingDataTrackStatus): 1 when tracking data is present, 0 when an error
                message is returned instead.
            shipment_status (int | Unset): Numeric Shiprocket shipment status; present only in the SR-GO / tracking_details
                branch (empty string when the shipment status is unset).
            shipment_track (list[TrackShipmentResponse200TrackingDataShipmentTrackItem] | Unset): Shipment-level tracking
                summary. On the primary path this is a single entry built from the shipment (includes courier_agent_details,
                courier_name, edd, pod, pod_status, rto_delivered_date); on the legacy path entries carry only id, service,
                shipment_type, description, consignee_address, contact_info, created_at and updated_at.
            shipment_track_activities (list[TrackShipmentResponse200TrackingDataShipmentTrackActivitiesItem] | Unset): Scan-
                level activity history, newest first. On the primary path entries carry date/status/activity/location/sr-
                status(/sr-status-label); on the legacy path they carry id/ship_track_id/date/location/activity.
            track_url (str | Unset): Public tracking page URL built from NEW_TRACK_URL + 'tracking/' + AWB (empty string
                when the shipment has no AWB in the tracking-details branch).
            etd (str | Unset): Estimated delivery date from the shipment record; empty string when absent.
            error (str | Unset): Present only when track_status=0 from the service-level guard branches. Values seen in
                source: 'Unauthorized, You do not have permission to perform this action', 'Unauthorized, You can not track
                hyperlocal shipment', 'Aahh! There is no activities found in our DB. Please have some patience it will be
                updated soon.', 'Your shipment has got cancelled, kindly reassign it.'
            qc_response (str | TrackShipmentResponse200TrackingDataQcResponseType0 | Unset): QC image and failure reason
                saved with the order; an empty string when the shipment has no order.
            qc_img_url (list[str] | Unset): Links to the quality-check photos taken for the shipment. Returned by the
                tracking service; absent or empty when the courier has not supplied the data.
            order_tag (str | Unset): Tag the order carries, when you set one. Returned by the tracking service; absent or
                empty when the courier has not supplied the data.
            npr (TrackShipmentResponse200TrackingDataNpr | Unset): Non-pickup details for the shipment, when a pickup
                attempt failed. Returned by the tracking service; absent or empty when the courier has not supplied the data.
            ndr (TrackShipmentResponse200TrackingDataNdr | Unset): Non-delivery details for the shipment, when a delivery
                attempt failed. Returned by the tracking service; absent or empty when the courier has not supplied the data.
     """

    track_status: TrackShipmentResponse200TrackingDataTrackStatus
    shipment_status: int | Unset = UNSET
    shipment_track: list[TrackShipmentResponse200TrackingDataShipmentTrackItem] | Unset = UNSET
    shipment_track_activities: list[TrackShipmentResponse200TrackingDataShipmentTrackActivitiesItem] | Unset = UNSET
    track_url: str | Unset = UNSET
    etd: str | Unset = UNSET
    error: str | Unset = UNSET
    qc_response: str | TrackShipmentResponse200TrackingDataQcResponseType0 | Unset = UNSET
    qc_img_url: list[str] | Unset = UNSET
    order_tag: str | Unset = UNSET
    npr: TrackShipmentResponse200TrackingDataNpr | Unset = UNSET
    ndr: TrackShipmentResponse200TrackingDataNdr | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_shipment_response_200_tracking_data_ndr import TrackShipmentResponse200TrackingDataNdr # noqa: PLC0415
        from ..models.track_shipment_response_200_tracking_data_npr import TrackShipmentResponse200TrackingDataNpr # noqa: PLC0415
        from ..models.track_shipment_response_200_tracking_data_qc_response_type_0 import TrackShipmentResponse200TrackingDataQcResponseType0 # noqa: PLC0415
        from ..models.track_shipment_response_200_tracking_data_shipment_track_activities_item import TrackShipmentResponse200TrackingDataShipmentTrackActivitiesItem # noqa: PLC0415
        from ..models.track_shipment_response_200_tracking_data_shipment_track_item import TrackShipmentResponse200TrackingDataShipmentTrackItem # noqa: PLC0415
        track_status: int = self.track_status

        shipment_status = self.shipment_status

        shipment_track: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.shipment_track, Unset):
            shipment_track = []
            for shipment_track_item_data in self.shipment_track:
                shipment_track_item = shipment_track_item_data.to_dict()
                shipment_track.append(shipment_track_item)



        shipment_track_activities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.shipment_track_activities, Unset):
            shipment_track_activities = []
            for shipment_track_activities_item_data in self.shipment_track_activities:
                shipment_track_activities_item = shipment_track_activities_item_data.to_dict()
                shipment_track_activities.append(shipment_track_activities_item)



        track_url = self.track_url

        etd = self.etd

        error = self.error

        qc_response: dict[str, Any] | str | Unset
        if isinstance(self.qc_response, Unset):
            qc_response = UNSET
        elif isinstance(self.qc_response, TrackShipmentResponse200TrackingDataQcResponseType0):
            qc_response = self.qc_response.to_dict()
        else:
            qc_response = self.qc_response

        qc_img_url: list[str] | Unset = UNSET
        if not isinstance(self.qc_img_url, Unset):
            qc_img_url = self.qc_img_url



        order_tag = self.order_tag

        npr: dict[str, Any] | Unset = UNSET
        if not isinstance(self.npr, Unset):
            npr = self.npr.to_dict()

        ndr: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ndr, Unset):
            ndr = self.ndr.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "track_status": track_status,
        })
        if shipment_status is not UNSET:
            field_dict["shipment_status"] = shipment_status
        if shipment_track is not UNSET:
            field_dict["shipment_track"] = shipment_track
        if shipment_track_activities is not UNSET:
            field_dict["shipment_track_activities"] = shipment_track_activities
        if track_url is not UNSET:
            field_dict["track_url"] = track_url
        if etd is not UNSET:
            field_dict["etd"] = etd
        if error is not UNSET:
            field_dict["error"] = error
        if qc_response is not UNSET:
            field_dict["qc_response"] = qc_response
        if qc_img_url is not UNSET:
            field_dict["qc_img_url"] = qc_img_url
        if order_tag is not UNSET:
            field_dict["order_tag"] = order_tag
        if npr is not UNSET:
            field_dict["npr"] = npr
        if ndr is not UNSET:
            field_dict["ndr"] = ndr

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.track_shipment_response_200_tracking_data_ndr import TrackShipmentResponse200TrackingDataNdr # noqa: PLC0415
        from ..models.track_shipment_response_200_tracking_data_npr import TrackShipmentResponse200TrackingDataNpr # noqa: PLC0415
        from ..models.track_shipment_response_200_tracking_data_qc_response_type_0 import TrackShipmentResponse200TrackingDataQcResponseType0 # noqa: PLC0415
        from ..models.track_shipment_response_200_tracking_data_shipment_track_activities_item import TrackShipmentResponse200TrackingDataShipmentTrackActivitiesItem # noqa: PLC0415
        from ..models.track_shipment_response_200_tracking_data_shipment_track_item import TrackShipmentResponse200TrackingDataShipmentTrackItem # noqa: PLC0415
        d = dict(src_dict)
        track_status = check_track_shipment_response_200_tracking_data_track_status(d.pop("track_status"))




        shipment_status = d.pop("shipment_status", UNSET)

        _shipment_track = d.pop("shipment_track", UNSET)
        shipment_track: list[TrackShipmentResponse200TrackingDataShipmentTrackItem] | Unset = UNSET
        if _shipment_track is not UNSET:
            shipment_track = []
            for shipment_track_item_data in _shipment_track:
                shipment_track_item = TrackShipmentResponse200TrackingDataShipmentTrackItem.from_dict(shipment_track_item_data)



                shipment_track.append(shipment_track_item)


        _shipment_track_activities = d.pop("shipment_track_activities", UNSET)
        shipment_track_activities: list[TrackShipmentResponse200TrackingDataShipmentTrackActivitiesItem] | Unset = UNSET
        if _shipment_track_activities is not UNSET:
            shipment_track_activities = []
            for shipment_track_activities_item_data in _shipment_track_activities:
                shipment_track_activities_item = TrackShipmentResponse200TrackingDataShipmentTrackActivitiesItem.from_dict(shipment_track_activities_item_data)



                shipment_track_activities.append(shipment_track_activities_item)


        track_url = d.pop("track_url", UNSET)

        etd = d.pop("etd", UNSET)

        error = d.pop("error", UNSET)

        def _parse_qc_response(data: object) -> str | TrackShipmentResponse200TrackingDataQcResponseType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                qc_response_type_0 = TrackShipmentResponse200TrackingDataQcResponseType0.from_dict(data)



                return qc_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | TrackShipmentResponse200TrackingDataQcResponseType0 | Unset, data)

        qc_response = _parse_qc_response(d.pop("qc_response", UNSET))


        qc_img_url = cast(list[str], d.pop("qc_img_url", UNSET))


        order_tag = d.pop("order_tag", UNSET)

        _npr = d.pop("npr", UNSET)
        npr: TrackShipmentResponse200TrackingDataNpr | Unset
        if isinstance(_npr,  Unset):
            npr = UNSET
        else:
            npr = TrackShipmentResponse200TrackingDataNpr.from_dict(_npr)




        _ndr = d.pop("ndr", UNSET)
        ndr: TrackShipmentResponse200TrackingDataNdr | Unset
        if isinstance(_ndr,  Unset):
            ndr = UNSET
        else:
            ndr = TrackShipmentResponse200TrackingDataNdr.from_dict(_ndr)




        track_shipment_response_200_tracking_data = cls(
            track_status=track_status,
            shipment_status=shipment_status,
            shipment_track=shipment_track,
            shipment_track_activities=shipment_track_activities,
            track_url=track_url,
            etd=etd,
            error=error,
            qc_response=qc_response,
            qc_img_url=qc_img_url,
            order_tag=order_tag,
            npr=npr,
            ndr=ndr,
        )


        track_shipment_response_200_tracking_data.additional_properties = d
        return track_shipment_response_200_tracking_data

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
