from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_couriers_response_200_courier_data_item_call_before_delivery import check_list_couriers_response_200_courier_data_item_call_before_delivery
from ..models.list_couriers_response_200_courier_data_item_call_before_delivery import ListCouriersResponse200CourierDataItemCallBeforeDelivery
from ..models.list_couriers_response_200_courier_data_item_delivery_boy_contact import check_list_couriers_response_200_courier_data_item_delivery_boy_contact
from ..models.list_couriers_response_200_courier_data_item_delivery_boy_contact import ListCouriersResponse200CourierDataItemDeliveryBoyContact
from ..models.list_couriers_response_200_courier_data_item_pod_available import check_list_couriers_response_200_courier_data_item_pod_available
from ..models.list_couriers_response_200_courier_data_item_pod_available import ListCouriersResponse200CourierDataItemPodAvailable
from ..models.list_couriers_response_200_courier_data_item_realtime_tracking import check_list_couriers_response_200_courier_data_item_realtime_tracking
from ..models.list_couriers_response_200_courier_data_item_realtime_tracking import ListCouriersResponse200CourierDataItemRealtimeTracking
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ListCouriersResponse200CourierDataItem")



@_attrs_define
class ListCouriersResponse200CourierDataItem:
    """ 
        Attributes:
            is_own_key_courier (int | Unset): 1 when the entry is an own-key courier, else 0.
            ownkey_courier_id (int | Unset): Own-key courier id, 0 for standard couriers.
            id (int | Unset): Courier id.
            min_weight (float | Unset): Minimum chargeable weight for the courier.
            base_courier_id (int | Unset): Underlying base courier id.
            name (str | Unset): Courier display name.
            use_sr_postcodes (int | Unset): Whether Shiprocket postcode serviceability is used.
            type_ (int | Unset): courier_priority type value, 0 when unset.
            status (int | Unset): Activation status for the company; 1 when enabled.
            courier_type (int | Unset): Courier type constant (standard vs own-key).
            master_company (str | Unset): Parent courier company name.
            service_type (int | Unset): Ship type of the courier.
            mode (int | Unset): Courier transport mode.
            realtime_tracking (ListCouriersResponse200CourierDataItemRealtimeTracking | Unset): Tracking capability.
            delivery_boy_contact (ListCouriersResponse200CourierDataItemDeliveryBoyContact | Unset): Delivery agent contact
                availability.
            pod_available (ListCouriersResponse200CourierDataItemPodAvailable | Unset): Proof-of-delivery availability.
            call_before_delivery (ListCouriersResponse200CourierDataItemCallBeforeDelivery | Unset): Call-before-delivery
                support.
            activated_date (datetime.date | Unset): Date the courier was activated/modified for the company (Y-m-d), or
                null.
            newest_date (datetime.date | None | Unset): Courier created_at as Y-m-d, or null.
            shipment_count (str | Unset): Always empty string.
            is_hyperlocal (int | Unset): 1 when ship_type is hyperlocal (3), else 0.
            show_india_post_popup (bool | Unset): Only present for India Post variant couriers (ids 389/396/604).
            show_activate_button (bool | Unset): Only present for India Post couriers; true when the courier is not yet
                activated on your account.
            request_button_disabled (bool | Unset): Only present for India Post / India Post BP couriers.
     """

    is_own_key_courier: int | Unset = UNSET
    ownkey_courier_id: int | Unset = UNSET
    id: int | Unset = UNSET
    min_weight: float | Unset = UNSET
    base_courier_id: int | Unset = UNSET
    name: str | Unset = UNSET
    use_sr_postcodes: int | Unset = UNSET
    type_: int | Unset = UNSET
    status: int | Unset = UNSET
    courier_type: int | Unset = UNSET
    master_company: str | Unset = UNSET
    service_type: int | Unset = UNSET
    mode: int | Unset = UNSET
    realtime_tracking: ListCouriersResponse200CourierDataItemRealtimeTracking | Unset = UNSET
    delivery_boy_contact: ListCouriersResponse200CourierDataItemDeliveryBoyContact | Unset = UNSET
    pod_available: ListCouriersResponse200CourierDataItemPodAvailable | Unset = UNSET
    call_before_delivery: ListCouriersResponse200CourierDataItemCallBeforeDelivery | Unset = UNSET
    activated_date: datetime.date | Unset = UNSET
    newest_date: datetime.date | None | Unset = UNSET
    shipment_count: str | Unset = UNSET
    is_hyperlocal: int | Unset = UNSET
    show_india_post_popup: bool | Unset = UNSET
    show_activate_button: bool | Unset = UNSET
    request_button_disabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        is_own_key_courier = self.is_own_key_courier

        ownkey_courier_id = self.ownkey_courier_id

        id = self.id

        min_weight = self.min_weight

        base_courier_id = self.base_courier_id

        name = self.name

        use_sr_postcodes = self.use_sr_postcodes

        type_ = self.type_

        status = self.status

        courier_type = self.courier_type

        master_company = self.master_company

        service_type = self.service_type

        mode = self.mode

        realtime_tracking: str | Unset = UNSET
        if not isinstance(self.realtime_tracking, Unset):
            realtime_tracking = self.realtime_tracking


        delivery_boy_contact: str | Unset = UNSET
        if not isinstance(self.delivery_boy_contact, Unset):
            delivery_boy_contact = self.delivery_boy_contact


        pod_available: str | Unset = UNSET
        if not isinstance(self.pod_available, Unset):
            pod_available = self.pod_available


        call_before_delivery: str | Unset = UNSET
        if not isinstance(self.call_before_delivery, Unset):
            call_before_delivery = self.call_before_delivery


        activated_date: str | Unset = UNSET
        if not isinstance(self.activated_date, Unset):
            activated_date = self.activated_date.isoformat()

        newest_date: None | str | Unset
        if isinstance(self.newest_date, Unset):
            newest_date = UNSET
        elif isinstance(self.newest_date, datetime.date):
            newest_date = self.newest_date.isoformat()
        else:
            newest_date = self.newest_date

        shipment_count = self.shipment_count

        is_hyperlocal = self.is_hyperlocal

        show_india_post_popup = self.show_india_post_popup

        show_activate_button = self.show_activate_button

        request_button_disabled = self.request_button_disabled


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if is_own_key_courier is not UNSET:
            field_dict["is_own_key_courier"] = is_own_key_courier
        if ownkey_courier_id is not UNSET:
            field_dict["ownkey_courier_id"] = ownkey_courier_id
        if id is not UNSET:
            field_dict["id"] = id
        if min_weight is not UNSET:
            field_dict["min_weight"] = min_weight
        if base_courier_id is not UNSET:
            field_dict["base_courier_id"] = base_courier_id
        if name is not UNSET:
            field_dict["name"] = name
        if use_sr_postcodes is not UNSET:
            field_dict["use_sr_postcodes"] = use_sr_postcodes
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if courier_type is not UNSET:
            field_dict["courier_type"] = courier_type
        if master_company is not UNSET:
            field_dict["master_company"] = master_company
        if service_type is not UNSET:
            field_dict["service_type"] = service_type
        if mode is not UNSET:
            field_dict["mode"] = mode
        if realtime_tracking is not UNSET:
            field_dict["realtime_tracking"] = realtime_tracking
        if delivery_boy_contact is not UNSET:
            field_dict["delivery_boy_contact"] = delivery_boy_contact
        if pod_available is not UNSET:
            field_dict["pod_available"] = pod_available
        if call_before_delivery is not UNSET:
            field_dict["call_before_delivery"] = call_before_delivery
        if activated_date is not UNSET:
            field_dict["activated_date"] = activated_date
        if newest_date is not UNSET:
            field_dict["newest_date"] = newest_date
        if shipment_count is not UNSET:
            field_dict["shipment_count"] = shipment_count
        if is_hyperlocal is not UNSET:
            field_dict["is_hyperlocal"] = is_hyperlocal
        if show_india_post_popup is not UNSET:
            field_dict["show_india_post_popup"] = show_india_post_popup
        if show_activate_button is not UNSET:
            field_dict["show_activate_button"] = show_activate_button
        if request_button_disabled is not UNSET:
            field_dict["request_button_disabled"] = request_button_disabled

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_own_key_courier = d.pop("is_own_key_courier", UNSET)

        ownkey_courier_id = d.pop("ownkey_courier_id", UNSET)

        id = d.pop("id", UNSET)

        min_weight = d.pop("min_weight", UNSET)

        base_courier_id = d.pop("base_courier_id", UNSET)

        name = d.pop("name", UNSET)

        use_sr_postcodes = d.pop("use_sr_postcodes", UNSET)

        type_ = d.pop("type", UNSET)

        status = d.pop("status", UNSET)

        courier_type = d.pop("courier_type", UNSET)

        master_company = d.pop("master_company", UNSET)

        service_type = d.pop("service_type", UNSET)

        mode = d.pop("mode", UNSET)

        _realtime_tracking = d.pop("realtime_tracking", UNSET)
        realtime_tracking: ListCouriersResponse200CourierDataItemRealtimeTracking | Unset
        if isinstance(_realtime_tracking,  Unset):
            realtime_tracking = UNSET
        else:
            realtime_tracking = check_list_couriers_response_200_courier_data_item_realtime_tracking(_realtime_tracking)




        _delivery_boy_contact = d.pop("delivery_boy_contact", UNSET)
        delivery_boy_contact: ListCouriersResponse200CourierDataItemDeliveryBoyContact | Unset
        if isinstance(_delivery_boy_contact,  Unset):
            delivery_boy_contact = UNSET
        else:
            delivery_boy_contact = check_list_couriers_response_200_courier_data_item_delivery_boy_contact(_delivery_boy_contact)




        _pod_available = d.pop("pod_available", UNSET)
        pod_available: ListCouriersResponse200CourierDataItemPodAvailable | Unset
        if isinstance(_pod_available,  Unset):
            pod_available = UNSET
        else:
            pod_available = check_list_couriers_response_200_courier_data_item_pod_available(_pod_available)




        _call_before_delivery = d.pop("call_before_delivery", UNSET)
        call_before_delivery: ListCouriersResponse200CourierDataItemCallBeforeDelivery | Unset
        if isinstance(_call_before_delivery,  Unset):
            call_before_delivery = UNSET
        else:
            call_before_delivery = check_list_couriers_response_200_courier_data_item_call_before_delivery(_call_before_delivery)




        _activated_date = d.pop("activated_date", UNSET)
        activated_date: datetime.date | Unset
        if isinstance(_activated_date,  Unset):
            activated_date = UNSET
        else:
            activated_date = datetime.date.fromisoformat(_activated_date)




        def _parse_newest_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                newest_date_type_0 = datetime.date.fromisoformat(data)



                return newest_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        newest_date = _parse_newest_date(d.pop("newest_date", UNSET))


        shipment_count = d.pop("shipment_count", UNSET)

        is_hyperlocal = d.pop("is_hyperlocal", UNSET)

        show_india_post_popup = d.pop("show_india_post_popup", UNSET)

        show_activate_button = d.pop("show_activate_button", UNSET)

        request_button_disabled = d.pop("request_button_disabled", UNSET)

        list_couriers_response_200_courier_data_item = cls(
            is_own_key_courier=is_own_key_courier,
            ownkey_courier_id=ownkey_courier_id,
            id=id,
            min_weight=min_weight,
            base_courier_id=base_courier_id,
            name=name,
            use_sr_postcodes=use_sr_postcodes,
            type_=type_,
            status=status,
            courier_type=courier_type,
            master_company=master_company,
            service_type=service_type,
            mode=mode,
            realtime_tracking=realtime_tracking,
            delivery_boy_contact=delivery_boy_contact,
            pod_available=pod_available,
            call_before_delivery=call_before_delivery,
            activated_date=activated_date,
            newest_date=newest_date,
            shipment_count=shipment_count,
            is_hyperlocal=is_hyperlocal,
            show_india_post_popup=show_india_post_popup,
            show_activate_button=show_activate_button,
            request_button_disabled=request_button_disabled,
        )


        list_couriers_response_200_courier_data_item.additional_properties = d
        return list_couriers_response_200_courier_data_item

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
