from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.track_awb_response_200_tracking_data_error import check_track_awb_response_200_tracking_data_error
from ..models.track_awb_response_200_tracking_data_error import TrackAwbResponse200TrackingDataError
from ..models.track_awb_response_200_tracking_data_track_status import check_track_awb_response_200_tracking_data_track_status
from ..models.track_awb_response_200_tracking_data_track_status import TrackAwbResponse200TrackingDataTrackStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.shipment_track import ShipmentTrack
  from ..models.track_awb_response_200_tracking_data_ndr import TrackAwbResponse200TrackingDataNdr
  from ..models.track_awb_response_200_tracking_data_npr import TrackAwbResponse200TrackingDataNpr
  from ..models.track_awb_response_200_tracking_data_qc_response_type_0 import TrackAwbResponse200TrackingDataQcResponseType0
  from ..models.track_awb_response_200_tracking_data_shipment_track_activities_item import TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem





T = TypeVar("T", bound="TrackAwbResponse200TrackingData")



@_attrs_define
class TrackAwbResponse200TrackingData:
    """ 
        Attributes:
            track_status (TrackAwbResponse200TrackingDataTrackStatus | Unset): 1 when tracking activities exist, 0 when none
                were found or the tracking lookup failed.
            shipment_status (int | str | Unset): Shipment status ID (see [Tracking statuses](/guides/tracking-statuses/));
                empty string when unknown.
            shipment_track (list[ShipmentTrack] | Unset):
            shipment_track_activities (list[TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem] | Unset):
            track_url (str | Unset): Public tracking page URL built from config env_key.NEW_TRACK_URL + 'tracking/' + AWB;
                empty string when the AWB is unknown.
            etd (str | Unset): Estimated delivery date of the shipment, or an empty string. Primary path only.
            qc_response (str | TrackAwbResponse200TrackingDataQcResponseType0 | Unset):
            error (TrackAwbResponse200TrackingDataError | Unset): Present only when track_status is 0.
            qc_img_url (list[str] | Unset): Links to the quality-check photos taken for the shipment. Returned by the
                tracking service; absent or empty when the courier has not supplied the data.
            order_tag (str | Unset): Tag the order carries, when you set one. Returned by the tracking service; absent or
                empty when the courier has not supplied the data.
            npr (TrackAwbResponse200TrackingDataNpr | Unset): Non-pickup details for the shipment, when a pickup attempt
                failed. Returned by the tracking service; absent or empty when the courier has not supplied the data.
            ndr (TrackAwbResponse200TrackingDataNdr | Unset): Non-delivery details for the shipment, when a delivery attempt
                failed. Returned by the tracking service; absent or empty when the courier has not supplied the data.
     """

    track_status: TrackAwbResponse200TrackingDataTrackStatus | Unset = UNSET
    shipment_status: int | str | Unset = UNSET
    shipment_track: list[ShipmentTrack] | Unset = UNSET
    shipment_track_activities: list[TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem] | Unset = UNSET
    track_url: str | Unset = UNSET
    etd: str | Unset = UNSET
    qc_response: str | TrackAwbResponse200TrackingDataQcResponseType0 | Unset = UNSET
    error: TrackAwbResponse200TrackingDataError | Unset = UNSET
    qc_img_url: list[str] | Unset = UNSET
    order_tag: str | Unset = UNSET
    npr: TrackAwbResponse200TrackingDataNpr | Unset = UNSET
    ndr: TrackAwbResponse200TrackingDataNdr | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.shipment_track import ShipmentTrack # noqa: PLC0415
        from ..models.track_awb_response_200_tracking_data_ndr import TrackAwbResponse200TrackingDataNdr # noqa: PLC0415
        from ..models.track_awb_response_200_tracking_data_npr import TrackAwbResponse200TrackingDataNpr # noqa: PLC0415
        from ..models.track_awb_response_200_tracking_data_qc_response_type_0 import TrackAwbResponse200TrackingDataQcResponseType0 # noqa: PLC0415
        from ..models.track_awb_response_200_tracking_data_shipment_track_activities_item import TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem # noqa: PLC0415
        track_status: int | Unset = UNSET
        if not isinstance(self.track_status, Unset):
            track_status = self.track_status


        shipment_status: int | str | Unset
        if isinstance(self.shipment_status, Unset):
            shipment_status = UNSET
        else:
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
        elif isinstance(self.qc_response, TrackAwbResponse200TrackingDataQcResponseType0):
            qc_response = self.qc_response.to_dict()
        else:
            qc_response = self.qc_response

        error: str | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error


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
        if error is not UNSET:
            field_dict["error"] = error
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
        from ..models.shipment_track import ShipmentTrack # noqa: PLC0415
        from ..models.track_awb_response_200_tracking_data_ndr import TrackAwbResponse200TrackingDataNdr # noqa: PLC0415
        from ..models.track_awb_response_200_tracking_data_npr import TrackAwbResponse200TrackingDataNpr # noqa: PLC0415
        from ..models.track_awb_response_200_tracking_data_qc_response_type_0 import TrackAwbResponse200TrackingDataQcResponseType0 # noqa: PLC0415
        from ..models.track_awb_response_200_tracking_data_shipment_track_activities_item import TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem # noqa: PLC0415
        d = dict(src_dict)
        _track_status = d.pop("track_status", UNSET)
        track_status: TrackAwbResponse200TrackingDataTrackStatus | Unset
        if isinstance(_track_status,  Unset):
            track_status = UNSET
        else:
            track_status = check_track_awb_response_200_tracking_data_track_status(_track_status)




        def _parse_shipment_status(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        shipment_status = _parse_shipment_status(d.pop("shipment_status", UNSET))


        _shipment_track = d.pop("shipment_track", UNSET)
        shipment_track: list[ShipmentTrack] | Unset = UNSET
        if _shipment_track is not UNSET:
            shipment_track = []
            for shipment_track_item_data in _shipment_track:
                shipment_track_item = ShipmentTrack.from_dict(shipment_track_item_data)



                shipment_track.append(shipment_track_item)


        _shipment_track_activities = d.pop("shipment_track_activities", UNSET)
        shipment_track_activities: list[TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem] | Unset = UNSET
        if _shipment_track_activities is not UNSET:
            shipment_track_activities = []
            for shipment_track_activities_item_data in _shipment_track_activities:
                shipment_track_activities_item = TrackAwbResponse200TrackingDataShipmentTrackActivitiesItem.from_dict(shipment_track_activities_item_data)



                shipment_track_activities.append(shipment_track_activities_item)


        track_url = d.pop("track_url", UNSET)

        etd = d.pop("etd", UNSET)

        def _parse_qc_response(data: object) -> str | TrackAwbResponse200TrackingDataQcResponseType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                qc_response_type_0 = TrackAwbResponse200TrackingDataQcResponseType0.from_dict(data)



                return qc_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | TrackAwbResponse200TrackingDataQcResponseType0 | Unset, data)

        qc_response = _parse_qc_response(d.pop("qc_response", UNSET))


        _error = d.pop("error", UNSET)
        error: TrackAwbResponse200TrackingDataError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = check_track_awb_response_200_tracking_data_error(_error)




        qc_img_url = cast(list[str], d.pop("qc_img_url", UNSET))


        order_tag = d.pop("order_tag", UNSET)

        _npr = d.pop("npr", UNSET)
        npr: TrackAwbResponse200TrackingDataNpr | Unset
        if isinstance(_npr,  Unset):
            npr = UNSET
        else:
            npr = TrackAwbResponse200TrackingDataNpr.from_dict(_npr)




        _ndr = d.pop("ndr", UNSET)
        ndr: TrackAwbResponse200TrackingDataNdr | Unset
        if isinstance(_ndr,  Unset):
            ndr = UNSET
        else:
            ndr = TrackAwbResponse200TrackingDataNdr.from_dict(_ndr)




        track_awb_response_200_tracking_data = cls(
            track_status=track_status,
            shipment_status=shipment_status,
            shipment_track=shipment_track,
            shipment_track_activities=shipment_track_activities,
            track_url=track_url,
            etd=etd,
            qc_response=qc_response,
            error=error,
            qc_img_url=qc_img_url,
            order_tag=order_tag,
            npr=npr,
            ndr=ndr,
        )


        track_awb_response_200_tracking_data.additional_properties = d
        return track_awb_response_200_tracking_data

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
