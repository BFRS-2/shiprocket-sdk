from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.assign_international_awb_body_offline_discount_details import AssignInternationalAwbBodyOfflineDiscountDetails
  from ..models.assign_international_awb_body_recommendation_rule import AssignInternationalAwbBodyRecommendationRule





T = TypeVar("T", bound="AssignInternationalAwbBody")



@_attrs_define
class AssignInternationalAwbBody:
    """ 
        Attributes:
            shipment_id (list[int]): The shipment id of the order you want to create the AWB for. Required unless order_id
                is sent.
            courier_id (int | Unset): The courier id of the courier service you want to select. The default courier is
                selected in case no id is specified.
            status (str | Unset): Use this to change the courier of a shipment. Value: reassign. At most three AWB
                assignments per shipment per calendar day are allowed, counting the first assignment and each reassignment; a
                further reassignment is refused until the next day. Reassignment is also refused once the shipment is out for
                pickup or beyond.
            order_id (list[int] | Unset): Shiprocket order id(s). Required when shipment_id is not sent. More than one id
                routes the request to the queued bulk-assign path.
            channel_order_id (list[str] | Unset): Seller/channel order reference(s). It does not satisfy the
                shipment_id/order_id validator on its own.
            requested_courier_id (int | Unset): Originally requested courier id; when present it prevents the wrapper/ownkey
                path from clearing `courier_id`.
            is_return (bool | Unset): Marks the shipment as a return assignment.
            is_rto_same (bool | Unset): When explicitly sent as false, the selected courier must support a distinct RTO
                address (`no_different_rto_address`) and the seller must have one configured (`no_rto_address`).
            quote_number (str | Unset): Marine (Agraga) quote number for international orders; threaded into
                `shipment_info.quote_id` and persisted onto the order. Back-compat alias for lcl_quote_num / fcl_quote_num.
            lcl_quote_num (str | Unset): LCL marine quote number for international orders (used when quote_number is
                absent).
            fcl_quote_num (str | Unset): FCL marine quote number for international orders (used when quote_number and
                lcl_quote_num are absent).
            marine_carrier_id (int | Unset): FCL marine carrier to book directly against (skips the courier ranking). Only
                used for international orders.
            offline_discount_details (AssignInternationalAwbBodyOfflineDiscountDetails | Unset): Offline franchisee discount
                details; validated on international orders and rejected with 400 when invalid. May depend on your account
                settings.
            service_type (str | Unset): Courier service type label passed through to the courier adapter.
            weight (float | Unset): Declared shipment weight in kg; the applied weight is recomputed as max(shipment weight,
                volumetric weight).
            manifest_id (str | Unset): Manifest reference to associate the generated AWB with.
            is_insurance_opt (bool | Unset): Opt-in flag for shipment insurance on this assignment.
            pickup_schedule_time (str | Unset): Requested pickup slot/time when the assignment also schedules a pickup.
            recommendation_rule (AssignInternationalAwbBodyRecommendationRule | Unset): Courier recommendation rule context
                used when smart assignment picks the courier.
            ship_now_screen (bool | Unset): Indicates the assignment was triggered from the Ship Now screen.
     """

    shipment_id: list[int]
    courier_id: int | Unset = UNSET
    status: str | Unset = UNSET
    order_id: list[int] | Unset = UNSET
    channel_order_id: list[str] | Unset = UNSET
    requested_courier_id: int | Unset = UNSET
    is_return: bool | Unset = UNSET
    is_rto_same: bool | Unset = UNSET
    quote_number: str | Unset = UNSET
    lcl_quote_num: str | Unset = UNSET
    fcl_quote_num: str | Unset = UNSET
    marine_carrier_id: int | Unset = UNSET
    offline_discount_details: AssignInternationalAwbBodyOfflineDiscountDetails | Unset = UNSET
    service_type: str | Unset = UNSET
    weight: float | Unset = UNSET
    manifest_id: str | Unset = UNSET
    is_insurance_opt: bool | Unset = UNSET
    pickup_schedule_time: str | Unset = UNSET
    recommendation_rule: AssignInternationalAwbBodyRecommendationRule | Unset = UNSET
    ship_now_screen: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.assign_international_awb_body_offline_discount_details import AssignInternationalAwbBodyOfflineDiscountDetails # noqa: PLC0415
        from ..models.assign_international_awb_body_recommendation_rule import AssignInternationalAwbBodyRecommendationRule # noqa: PLC0415
        shipment_id = self.shipment_id



        courier_id = self.courier_id

        status = self.status

        order_id: list[int] | Unset = UNSET
        if not isinstance(self.order_id, Unset):
            order_id = self.order_id



        channel_order_id: list[str] | Unset = UNSET
        if not isinstance(self.channel_order_id, Unset):
            channel_order_id = self.channel_order_id



        requested_courier_id = self.requested_courier_id

        is_return = self.is_return

        is_rto_same = self.is_rto_same

        quote_number = self.quote_number

        lcl_quote_num = self.lcl_quote_num

        fcl_quote_num = self.fcl_quote_num

        marine_carrier_id = self.marine_carrier_id

        offline_discount_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.offline_discount_details, Unset):
            offline_discount_details = self.offline_discount_details.to_dict()

        service_type = self.service_type

        weight = self.weight

        manifest_id = self.manifest_id

        is_insurance_opt = self.is_insurance_opt

        pickup_schedule_time = self.pickup_schedule_time

        recommendation_rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recommendation_rule, Unset):
            recommendation_rule = self.recommendation_rule.to_dict()

        ship_now_screen = self.ship_now_screen


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "shipment_id": shipment_id,
        })
        if courier_id is not UNSET:
            field_dict["courier_id"] = courier_id
        if status is not UNSET:
            field_dict["status"] = status
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if requested_courier_id is not UNSET:
            field_dict["requested_courier_id"] = requested_courier_id
        if is_return is not UNSET:
            field_dict["is_return"] = is_return
        if is_rto_same is not UNSET:
            field_dict["is_rto_same"] = is_rto_same
        if quote_number is not UNSET:
            field_dict["quote_number"] = quote_number
        if lcl_quote_num is not UNSET:
            field_dict["lcl_quote_num"] = lcl_quote_num
        if fcl_quote_num is not UNSET:
            field_dict["fcl_quote_num"] = fcl_quote_num
        if marine_carrier_id is not UNSET:
            field_dict["marine_carrier_id"] = marine_carrier_id
        if offline_discount_details is not UNSET:
            field_dict["offline_discount_details"] = offline_discount_details
        if service_type is not UNSET:
            field_dict["service_type"] = service_type
        if weight is not UNSET:
            field_dict["weight"] = weight
        if manifest_id is not UNSET:
            field_dict["manifest_id"] = manifest_id
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if pickup_schedule_time is not UNSET:
            field_dict["pickup_schedule_time"] = pickup_schedule_time
        if recommendation_rule is not UNSET:
            field_dict["recommendation_rule"] = recommendation_rule
        if ship_now_screen is not UNSET:
            field_dict["ship_now_screen"] = ship_now_screen

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.assign_international_awb_body_offline_discount_details import AssignInternationalAwbBodyOfflineDiscountDetails # noqa: PLC0415
        from ..models.assign_international_awb_body_recommendation_rule import AssignInternationalAwbBodyRecommendationRule # noqa: PLC0415
        d = dict(src_dict)
        shipment_id = cast(list[int], d.pop("shipment_id"))


        courier_id = d.pop("courier_id", UNSET)

        status = d.pop("status", UNSET)

        order_id = cast(list[int], d.pop("order_id", UNSET))


        channel_order_id = cast(list[str], d.pop("channel_order_id", UNSET))


        requested_courier_id = d.pop("requested_courier_id", UNSET)

        is_return = d.pop("is_return", UNSET)

        is_rto_same = d.pop("is_rto_same", UNSET)

        quote_number = d.pop("quote_number", UNSET)

        lcl_quote_num = d.pop("lcl_quote_num", UNSET)

        fcl_quote_num = d.pop("fcl_quote_num", UNSET)

        marine_carrier_id = d.pop("marine_carrier_id", UNSET)

        _offline_discount_details = d.pop("offline_discount_details", UNSET)
        offline_discount_details: AssignInternationalAwbBodyOfflineDiscountDetails | Unset
        if isinstance(_offline_discount_details,  Unset):
            offline_discount_details = UNSET
        else:
            offline_discount_details = AssignInternationalAwbBodyOfflineDiscountDetails.from_dict(_offline_discount_details)




        service_type = d.pop("service_type", UNSET)

        weight = d.pop("weight", UNSET)

        manifest_id = d.pop("manifest_id", UNSET)

        is_insurance_opt = d.pop("is_insurance_opt", UNSET)

        pickup_schedule_time = d.pop("pickup_schedule_time", UNSET)

        _recommendation_rule = d.pop("recommendation_rule", UNSET)
        recommendation_rule: AssignInternationalAwbBodyRecommendationRule | Unset
        if isinstance(_recommendation_rule,  Unset):
            recommendation_rule = UNSET
        else:
            recommendation_rule = AssignInternationalAwbBodyRecommendationRule.from_dict(_recommendation_rule)




        ship_now_screen = d.pop("ship_now_screen", UNSET)

        assign_international_awb_body = cls(
            shipment_id=shipment_id,
            courier_id=courier_id,
            status=status,
            order_id=order_id,
            channel_order_id=channel_order_id,
            requested_courier_id=requested_courier_id,
            is_return=is_return,
            is_rto_same=is_rto_same,
            quote_number=quote_number,
            lcl_quote_num=lcl_quote_num,
            fcl_quote_num=fcl_quote_num,
            marine_carrier_id=marine_carrier_id,
            offline_discount_details=offline_discount_details,
            service_type=service_type,
            weight=weight,
            manifest_id=manifest_id,
            is_insurance_opt=is_insurance_opt,
            pickup_schedule_time=pickup_schedule_time,
            recommendation_rule=recommendation_rule,
            ship_now_screen=ship_now_screen,
        )


        assign_international_awb_body.additional_properties = d
        return assign_international_awb_body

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
