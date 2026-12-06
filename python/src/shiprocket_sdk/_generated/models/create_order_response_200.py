from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateOrderResponse200")



@_attrs_define
class CreateOrderResponse200:
    """ 
        Attributes:
            status (str | Unset): Human-readable order status label (get_status('order', status)).
            status_code (int | Unset): Numeric order status code.
            onboarding_completed_now (bool | Unset): Whether this order completed the seller's onboarding.
            order_id (int | Unset): Shiprocket internal order id.
            shipment_id (int | Unset): Created shipment id, or null when no shipment was created.
            new_channel (bool | Unset): Whether a new custom channel was created for this order.
            channel_order_id (str | Unset): Seller's order_id as stored on the channel order (nullable).
            awb_code (None | str | Unset): Assigned AWB number, or empty string.
            courier_company_id (int | None | Unset): Assigned courier company id, or empty string when none.
            courier_name (None | str | Unset): Assigned courier name, or empty string.
            shipping_method (str | Unset): Present only when wrapper_api=true in the request.
            rain_flag (int | Unset): Present only when the order carries a rain flag.
            packaging_box_error (str | Unset): Always present; an empty string unless the packaging box could not be applied
                to the order, in which case it carries the error text.
            international_b2b_quote (bool | Unset): Present (true) for international B2B, ocean FCL and ocean LCL order
                types to supported destination countries.
            custom_order_id (str | Unset):
     """

    status: str | Unset = UNSET
    status_code: int | Unset = UNSET
    onboarding_completed_now: bool | Unset = UNSET
    order_id: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    new_channel: bool | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    awb_code: None | str | Unset = UNSET
    courier_company_id: int | None | Unset = UNSET
    courier_name: None | str | Unset = UNSET
    shipping_method: str | Unset = UNSET
    rain_flag: int | Unset = UNSET
    packaging_box_error: str | Unset = UNSET
    international_b2b_quote: bool | Unset = UNSET
    custom_order_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status

        status_code = self.status_code

        onboarding_completed_now = self.onboarding_completed_now

        order_id = self.order_id

        shipment_id = self.shipment_id

        new_channel = self.new_channel

        channel_order_id = self.channel_order_id

        awb_code: None | str | Unset
        if isinstance(self.awb_code, Unset):
            awb_code = UNSET
        else:
            awb_code = self.awb_code

        courier_company_id: int | None | Unset
        if isinstance(self.courier_company_id, Unset):
            courier_company_id = UNSET
        else:
            courier_company_id = self.courier_company_id

        courier_name: None | str | Unset
        if isinstance(self.courier_name, Unset):
            courier_name = UNSET
        else:
            courier_name = self.courier_name

        shipping_method = self.shipping_method

        rain_flag = self.rain_flag

        packaging_box_error = self.packaging_box_error

        international_b2b_quote = self.international_b2b_quote

        custom_order_id = self.custom_order_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if onboarding_completed_now is not UNSET:
            field_dict["onboarding_completed_now"] = onboarding_completed_now
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if new_channel is not UNSET:
            field_dict["new_channel"] = new_channel
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if rain_flag is not UNSET:
            field_dict["rain_flag"] = rain_flag
        if packaging_box_error is not UNSET:
            field_dict["packaging_box_error"] = packaging_box_error
        if international_b2b_quote is not UNSET:
            field_dict["international_b2b_quote"] = international_b2b_quote
        if custom_order_id is not UNSET:
            field_dict["custom_order_id"] = custom_order_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status", UNSET)

        status_code = d.pop("status_code", UNSET)

        onboarding_completed_now = d.pop("onboarding_completed_now", UNSET)

        order_id = d.pop("order_id", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        new_channel = d.pop("new_channel", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        def _parse_awb_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        awb_code = _parse_awb_code(d.pop("awb_code", UNSET))


        def _parse_courier_company_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        courier_company_id = _parse_courier_company_id(d.pop("courier_company_id", UNSET))


        def _parse_courier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        courier_name = _parse_courier_name(d.pop("courier_name", UNSET))


        shipping_method = d.pop("shipping_method", UNSET)

        rain_flag = d.pop("rain_flag", UNSET)

        packaging_box_error = d.pop("packaging_box_error", UNSET)

        international_b2b_quote = d.pop("international_b2b_quote", UNSET)

        custom_order_id = d.pop("custom_order_id", UNSET)

        create_order_response_200 = cls(
            status=status,
            status_code=status_code,
            onboarding_completed_now=onboarding_completed_now,
            order_id=order_id,
            shipment_id=shipment_id,
            new_channel=new_channel,
            channel_order_id=channel_order_id,
            awb_code=awb_code,
            courier_company_id=courier_company_id,
            courier_name=courier_name,
            shipping_method=shipping_method,
            rain_flag=rain_flag,
            packaging_box_error=packaging_box_error,
            international_b2b_quote=international_b2b_quote,
            custom_order_id=custom_order_id,
        )


        create_order_response_200.additional_properties = d
        return create_order_response_200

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
