from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_awbs_response_200_additional_property_tracking_data_customer_info import TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo
  from ..models.track_awbs_response_200_additional_property_tracking_data_ndr import TrackAwbsResponse200AdditionalPropertyTrackingDataNdr
  from ..models.track_awbs_response_200_additional_property_tracking_data_npr import TrackAwbsResponse200AdditionalPropertyTrackingDataNpr
  from ..models.track_awbs_response_200_additional_property_tracking_data_qc_response_type_0 import TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0
  from ..models.track_awbs_response_200_additional_property_tracking_data_shipment_track_activities_item import TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackActivitiesItem
  from ..models.track_awbs_response_200_additional_property_tracking_data_shipment_track_item import TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItem





T = TypeVar("T", bound="TrackAwbsResponse200AdditionalPropertyTrackingData")



@_attrs_define
class TrackAwbsResponse200AdditionalPropertyTrackingData:
    """ 
        Attributes:
            track_status (int | Unset): 1 when tracking activities exist, 0 when none were found or the tracking lookup
                failed.
            shipment_status (int | Unset): Shipment status ID (see [Tracking statuses](/guides/tracking-statuses/)).
            shipment_track (list[TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItem] | Unset): Single-
                element array with the shipment summary.
            shipment_track_activities (list[TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackActivitiesItem] |
                Unset): Scan activities sorted by date descending, merged from the stored courier tracking data (forward plus
                return legs).
            track_url (str | Unset): Public tracking page URL for the AWB.
            etd (str | Unset): Estimated delivery date from the shipment record; empty string when unset.
            qc_response (str | TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0 | Unset): Quality-check
                failure response for returns, when applicable.
            customer_info (TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo | Unset): Present only for mobile-
                number lookups.
            error (str | Unset): Present with track_status 0 when no activities exist for the AWB: 'Aahh! There is no
                activities found in our DB. Please have some patience it will be updated soon.'
            qc_img_url (list[str] | Unset): Links to the quality-check photos taken for the shipment.
            order_tag (str | Unset): Tag the order carries, when you set one.
            npr (TrackAwbsResponse200AdditionalPropertyTrackingDataNpr | Unset): Non-pickup details for the shipment, when a
                pickup attempt failed.
            ndr (TrackAwbsResponse200AdditionalPropertyTrackingDataNdr | Unset): Non-delivery details for the shipment, when
                a delivery attempt failed.
     """

    track_status: int | Unset = UNSET
    shipment_status: int | Unset = UNSET
    shipment_track: list[TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItem] | Unset = UNSET
    shipment_track_activities: list[TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackActivitiesItem] | Unset = UNSET
    track_url: str | Unset = UNSET
    etd: str | Unset = UNSET
    qc_response: str | TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0 | Unset = UNSET
    customer_info: TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo | Unset = UNSET
    error: str | Unset = UNSET
    qc_img_url: list[str] | Unset = UNSET
    order_tag: str | Unset = UNSET
    npr: TrackAwbsResponse200AdditionalPropertyTrackingDataNpr | Unset = UNSET
    ndr: TrackAwbsResponse200AdditionalPropertyTrackingDataNdr | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_awbs_response_200_additional_property_tracking_data_customer_info import TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_ndr import TrackAwbsResponse200AdditionalPropertyTrackingDataNdr # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_npr import TrackAwbsResponse200AdditionalPropertyTrackingDataNpr # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_qc_response_type_0 import TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0 # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_shipment_track_activities_item import TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackActivitiesItem # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_shipment_track_item import TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItem # noqa: PLC0415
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
        elif isinstance(self.qc_response, TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0):
            qc_response = self.qc_response.to_dict()
        else:
            qc_response = self.qc_response

        customer_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.customer_info, Unset):
            customer_info = self.customer_info.to_dict()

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
        if customer_info is not UNSET:
            field_dict["customer_info"] = customer_info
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
        from ..models.track_awbs_response_200_additional_property_tracking_data_customer_info import TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_ndr import TrackAwbsResponse200AdditionalPropertyTrackingDataNdr # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_npr import TrackAwbsResponse200AdditionalPropertyTrackingDataNpr # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_qc_response_type_0 import TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0 # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_shipment_track_activities_item import TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackActivitiesItem # noqa: PLC0415
        from ..models.track_awbs_response_200_additional_property_tracking_data_shipment_track_item import TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItem # noqa: PLC0415
        d = dict(src_dict)
        track_status = d.pop("track_status", UNSET)

        shipment_status = d.pop("shipment_status", UNSET)

        _shipment_track = d.pop("shipment_track", UNSET)
        shipment_track: list[TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItem] | Unset = UNSET
        if _shipment_track is not UNSET:
            shipment_track = []
            for shipment_track_item_data in _shipment_track:
                shipment_track_item = TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackItem.from_dict(shipment_track_item_data)



                shipment_track.append(shipment_track_item)


        _shipment_track_activities = d.pop("shipment_track_activities", UNSET)
        shipment_track_activities: list[TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackActivitiesItem] | Unset = UNSET
        if _shipment_track_activities is not UNSET:
            shipment_track_activities = []
            for shipment_track_activities_item_data in _shipment_track_activities:
                shipment_track_activities_item = TrackAwbsResponse200AdditionalPropertyTrackingDataShipmentTrackActivitiesItem.from_dict(shipment_track_activities_item_data)



                shipment_track_activities.append(shipment_track_activities_item)


        track_url = d.pop("track_url", UNSET)

        etd = d.pop("etd", UNSET)

        def _parse_qc_response(data: object) -> str | TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                qc_response_type_0 = TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0.from_dict(data)



                return qc_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | TrackAwbsResponse200AdditionalPropertyTrackingDataQcResponseType0 | Unset, data)

        qc_response = _parse_qc_response(d.pop("qc_response", UNSET))


        _customer_info = d.pop("customer_info", UNSET)
        customer_info: TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo | Unset
        if isinstance(_customer_info,  Unset):
            customer_info = UNSET
        else:
            customer_info = TrackAwbsResponse200AdditionalPropertyTrackingDataCustomerInfo.from_dict(_customer_info)




        error = d.pop("error", UNSET)

        qc_img_url = cast(list[str], d.pop("qc_img_url", UNSET))


        order_tag = d.pop("order_tag", UNSET)

        _npr = d.pop("npr", UNSET)
        npr: TrackAwbsResponse200AdditionalPropertyTrackingDataNpr | Unset
        if isinstance(_npr,  Unset):
            npr = UNSET
        else:
            npr = TrackAwbsResponse200AdditionalPropertyTrackingDataNpr.from_dict(_npr)




        _ndr = d.pop("ndr", UNSET)
        ndr: TrackAwbsResponse200AdditionalPropertyTrackingDataNdr | Unset
        if isinstance(_ndr,  Unset):
            ndr = UNSET
        else:
            ndr = TrackAwbsResponse200AdditionalPropertyTrackingDataNdr.from_dict(_ndr)




        track_awbs_response_200_additional_property_tracking_data = cls(
            track_status=track_status,
            shipment_status=shipment_status,
            shipment_track=shipment_track,
            shipment_track_activities=shipment_track_activities,
            track_url=track_url,
            etd=etd,
            qc_response=qc_response,
            customer_info=customer_info,
            error=error,
            qc_img_url=qc_img_url,
            order_tag=order_tag,
            npr=npr,
            ndr=ndr,
        )


        track_awbs_response_200_additional_property_tracking_data.additional_properties = d
        return track_awbs_response_200_additional_property_tracking_data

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
