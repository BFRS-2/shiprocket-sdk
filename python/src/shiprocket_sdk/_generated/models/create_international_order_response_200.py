from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateInternationalOrderResponse200")



@_attrs_define
class CreateInternationalOrderResponse200:
    """ 
        Attributes:
            order_id (int | Unset): Internal Shiprocket order id.
            shipment_id (int | Unset): Internal shipment id created for the order; null when no shipment was created.
            status (str | Unset): Human-readable order status resolved from the status code.
            status_code (int | Unset): Numeric order status code.
            onboarding_completed_now (bool | Unset): True when this call completed the seller's onboarding.
            awb_code (str | Unset): AWB assigned during creation; empty string when no AWB was assigned.
            courier_company_id (str | Unset): Shiprocket courier id when an AWB was assigned; empty string otherwise.
            courier_name (str | Unset): Courier name when an AWB was assigned; empty string otherwise.
            channel_order_id (str | Unset): Seller-supplied order reference stored against the order; null when the order
                has none.
            new_channel (bool | Unset): True when a new channel was created for this order.
            international_b2b_quote (bool | Unset): Present only for international CargoX B2B / ocean FCL / ocean LCL orders
                to a quote-supported country.
            custom_order_id (str | Unset):
            shipping_method (str | Unset): Returned only when the caller sets wrapper_api.
            rain_flag (int | Unset): Rain-risk flag copied from the created order; present only when non-empty.
            packaging_box_error (str | Unset): Always present; an empty string unless the packaging box could not be applied
                to the order, in which case it carries the error text.
            awb_assign_error (str | Unset): Error text when the automatic AWB assignment failed (returned with HTTP 400, not
                200).
     """

    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    status: str | Unset = UNSET
    status_code: int | Unset = UNSET
    onboarding_completed_now: bool | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_company_id: str | Unset = UNSET
    courier_name: str | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    new_channel: bool | Unset = UNSET
    international_b2b_quote: bool | Unset = UNSET
    custom_order_id: str | Unset = UNSET
    shipping_method: str | Unset = UNSET
    rain_flag: int | Unset = UNSET
    packaging_box_error: str | Unset = UNSET
    awb_assign_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        shipment_id = self.shipment_id

        status = self.status

        status_code = self.status_code

        onboarding_completed_now = self.onboarding_completed_now

        awb_code = self.awb_code

        courier_company_id = self.courier_company_id

        courier_name = self.courier_name

        channel_order_id = self.channel_order_id

        new_channel = self.new_channel

        international_b2b_quote = self.international_b2b_quote

        custom_order_id = self.custom_order_id

        shipping_method = self.shipping_method

        rain_flag = self.rain_flag

        packaging_box_error = self.packaging_box_error

        awb_assign_error = self.awb_assign_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if status is not UNSET:
            field_dict["status"] = status
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if onboarding_completed_now is not UNSET:
            field_dict["onboarding_completed_now"] = onboarding_completed_now
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if new_channel is not UNSET:
            field_dict["new_channel"] = new_channel
        if international_b2b_quote is not UNSET:
            field_dict["international_b2b_quote"] = international_b2b_quote
        if custom_order_id is not UNSET:
            field_dict["custom_order_id"] = custom_order_id
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if rain_flag is not UNSET:
            field_dict["rain_flag"] = rain_flag
        if packaging_box_error is not UNSET:
            field_dict["packaging_box_error"] = packaging_box_error
        if awb_assign_error is not UNSET:
            field_dict["awb_assign_error"] = awb_assign_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        status = d.pop("status", UNSET)

        status_code = d.pop("status_code", UNSET)

        onboarding_completed_now = d.pop("onboarding_completed_now", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        courier_company_id = d.pop("courier_company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        new_channel = d.pop("new_channel", UNSET)

        international_b2b_quote = d.pop("international_b2b_quote", UNSET)

        custom_order_id = d.pop("custom_order_id", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        rain_flag = d.pop("rain_flag", UNSET)

        packaging_box_error = d.pop("packaging_box_error", UNSET)

        awb_assign_error = d.pop("awb_assign_error", UNSET)

        create_international_order_response_200 = cls(
            order_id=order_id,
            shipment_id=shipment_id,
            status=status,
            status_code=status_code,
            onboarding_completed_now=onboarding_completed_now,
            awb_code=awb_code,
            courier_company_id=courier_company_id,
            courier_name=courier_name,
            channel_order_id=channel_order_id,
            new_channel=new_channel,
            international_b2b_quote=international_b2b_quote,
            custom_order_id=custom_order_id,
            shipping_method=shipping_method,
            rain_flag=rain_flag,
            packaging_box_error=packaging_box_error,
            awb_assign_error=awb_assign_error,
        )


        create_international_order_response_200.additional_properties = d
        return create_international_order_response_200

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
