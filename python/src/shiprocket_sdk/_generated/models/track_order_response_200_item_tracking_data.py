from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.track_order_response_200_item_tracking_data_track_status import check_track_order_response_200_item_tracking_data_track_status
from ..models.track_order_response_200_item_tracking_data_track_status import TrackOrderResponse200ItemTrackingDataTrackStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_order_response_200_item_tracking_data_ndr import TrackOrderResponse200ItemTrackingDataNdr
  from ..models.track_order_response_200_item_tracking_data_npr import TrackOrderResponse200ItemTrackingDataNpr
  from ..models.track_order_response_200_item_tracking_data_qc_response_type_0 import TrackOrderResponse200ItemTrackingDataQcResponseType0
  from ..models.track_order_response_200_item_tracking_data_shipment_track_activities_item import TrackOrderResponse200ItemTrackingDataShipmentTrackActivitiesItem
  from ..models.track_order_response_200_item_tracking_data_shipment_track_item import TrackOrderResponse200ItemTrackingDataShipmentTrackItem





T = TypeVar("T", bound="TrackOrderResponse200ItemTrackingData")



@_attrs_define
class TrackOrderResponse200ItemTrackingData:
    """ 
        Attributes:
            track_status (TrackOrderResponse200ItemTrackingDataTrackStatus | Unset): Always 1 on this route; tracking
                activities are available.
            shipment_status (int | Unset): Shipment status ID (see [Tracking statuses](/guides/tracking-statuses/)); empty
                string if the shipment has no status.
            shipment_track (list[TrackOrderResponse200ItemTrackingDataShipmentTrackItem] | Unset):
            shipment_track_activities (list[TrackOrderResponse200ItemTrackingDataShipmentTrackActivitiesItem] | Unset):
                Courier scan history sorted newest first (forward AWB activities merged with return AWB activities when
                present).
            track_url (str | Unset): Public tracking page URL for the AWB (NEW_TRACK_URL + 'tracking/' + awb).
            etd (str | Unset): Estimated delivery date stored on the shipment; empty string when unset.
            qc_response (str | TrackOrderResponse200ItemTrackingDataQcResponseType0 | Unset):
            qc_img_url (list[str] | Unset): Links to the quality-check photos taken for the shipment. Returned by the
                tracking service; absent or empty when the courier has not supplied the data.
            order_tag (str | Unset): Tag the order carries, when you set one. Returned by the tracking service; absent or
                empty when the courier has not supplied the data.
            npr (TrackOrderResponse200ItemTrackingDataNpr | Unset): Non-pickup details for the shipment, when a pickup
                attempt failed. Returned by the tracking service; absent or empty when the courier has not supplied the data.
            ndr (TrackOrderResponse200ItemTrackingDataNdr | Unset): Non-delivery details for the shipment, when a delivery
                attempt failed. Returned by the tracking service; absent or empty when the courier has not supplied the data.
     """

    track_status: TrackOrderResponse200ItemTrackingDataTrackStatus | Unset = UNSET
    shipment_status: int | Unset = UNSET
    shipment_track: list[TrackOrderResponse200ItemTrackingDataShipmentTrackItem] | Unset = UNSET
    shipment_track_activities: list[TrackOrderResponse200ItemTrackingDataShipmentTrackActivitiesItem] | Unset = UNSET
    track_url: str | Unset = UNSET
    etd: str | Unset = UNSET
    qc_response: str | TrackOrderResponse200ItemTrackingDataQcResponseType0 | Unset = UNSET
    qc_img_url: list[str] | Unset = UNSET
    order_tag: str | Unset = UNSET
    npr: TrackOrderResponse200ItemTrackingDataNpr | Unset = UNSET
    ndr: TrackOrderResponse200ItemTrackingDataNdr | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_order_response_200_item_tracking_data_ndr import TrackOrderResponse200ItemTrackingDataNdr # noqa: PLC0415
        from ..models.track_order_response_200_item_tracking_data_npr import TrackOrderResponse200ItemTrackingDataNpr # noqa: PLC0415
        from ..models.track_order_response_200_item_tracking_data_qc_response_type_0 import TrackOrderResponse200ItemTrackingDataQcResponseType0 # noqa: PLC0415
        from ..models.track_order_response_200_item_tracking_data_shipment_track_activities_item import TrackOrderResponse200ItemTrackingDataShipmentTrackActivitiesItem # noqa: PLC0415
        from ..models.track_order_response_200_item_tracking_data_shipment_track_item import TrackOrderResponse200ItemTrackingDataShipmentTrackItem # noqa: PLC0415
        track_status: int | Unset = UNSET
        if not isinstance(self.track_status, Unset):
            track_status = self.track_status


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

        qc_response: dict[str, Any] | str | Unset
        if isinstance(self.qc_response, Unset):
            qc_response = UNSET
        elif isinstance(self.qc_response, TrackOrderResponse200ItemTrackingDataQcResponseType0):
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
        })
        if track_status is not UNSET:
            field_dict["track_status"] = track_status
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
        from ..models.track_order_response_200_item_tracking_data_ndr import TrackOrderResponse200ItemTrackingDataNdr # noqa: PLC0415
        from ..models.track_order_response_200_item_tracking_data_npr import TrackOrderResponse200ItemTrackingDataNpr # noqa: PLC0415
        from ..models.track_order_response_200_item_tracking_data_qc_response_type_0 import TrackOrderResponse200ItemTrackingDataQcResponseType0 # noqa: PLC0415
        from ..models.track_order_response_200_item_tracking_data_shipment_track_activities_item import TrackOrderResponse200ItemTrackingDataShipmentTrackActivitiesItem # noqa: PLC0415
        from ..models.track_order_response_200_item_tracking_data_shipment_track_item import TrackOrderResponse200ItemTrackingDataShipmentTrackItem # noqa: PLC0415
        d = dict(src_dict)
        _track_status = d.pop("track_status", UNSET)
        track_status: TrackOrderResponse200ItemTrackingDataTrackStatus | Unset
        if isinstance(_track_status,  Unset):
            track_status = UNSET
        else:
            track_status = check_track_order_response_200_item_tracking_data_track_status(_track_status)




        shipment_status = d.pop("shipment_status", UNSET)

        _shipment_track = d.pop("shipment_track", UNSET)
        shipment_track: list[TrackOrderResponse200ItemTrackingDataShipmentTrackItem] | Unset = UNSET
        if _shipment_track is not UNSET:
            shipment_track = []
            for shipment_track_item_data in _shipment_track:
                shipment_track_item = TrackOrderResponse200ItemTrackingDataShipmentTrackItem.from_dict(shipment_track_item_data)



                shipment_track.append(shipment_track_item)


        _shipment_track_activities = d.pop("shipment_track_activities", UNSET)
        shipment_track_activities: list[TrackOrderResponse200ItemTrackingDataShipmentTrackActivitiesItem] | Unset = UNSET
        if _shipment_track_activities is not UNSET:
            shipment_track_activities = []
            for shipment_track_activities_item_data in _shipment_track_activities:
                shipment_track_activities_item = TrackOrderResponse200ItemTrackingDataShipmentTrackActivitiesItem.from_dict(shipment_track_activities_item_data)



                shipment_track_activities.append(shipment_track_activities_item)


        track_url = d.pop("track_url", UNSET)

        etd = d.pop("etd", UNSET)

        def _parse_qc_response(data: object) -> str | TrackOrderResponse200ItemTrackingDataQcResponseType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                qc_response_type_0 = TrackOrderResponse200ItemTrackingDataQcResponseType0.from_dict(data)



                return qc_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | TrackOrderResponse200ItemTrackingDataQcResponseType0 | Unset, data)

        qc_response = _parse_qc_response(d.pop("qc_response", UNSET))


        qc_img_url = cast(list[str], d.pop("qc_img_url", UNSET))


        order_tag = d.pop("order_tag", UNSET)

        _npr = d.pop("npr", UNSET)
        npr: TrackOrderResponse200ItemTrackingDataNpr | Unset
        if isinstance(_npr,  Unset):
            npr = UNSET
        else:
            npr = TrackOrderResponse200ItemTrackingDataNpr.from_dict(_npr)




        _ndr = d.pop("ndr", UNSET)
        ndr: TrackOrderResponse200ItemTrackingDataNdr | Unset
        if isinstance(_ndr,  Unset):
            ndr = UNSET
        else:
            ndr = TrackOrderResponse200ItemTrackingDataNdr.from_dict(_ndr)




        track_order_response_200_item_tracking_data = cls(
            track_status=track_status,
            shipment_status=shipment_status,
            shipment_track=shipment_track,
            shipment_track_activities=shipment_track_activities,
            track_url=track_url,
            etd=etd,
            qc_response=qc_response,
            qc_img_url=qc_img_url,
            order_tag=order_tag,
            npr=npr,
            ndr=ndr,
        )


        track_order_response_200_item_tracking_data.additional_properties = d
        return track_order_response_200_item_tracking_data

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
