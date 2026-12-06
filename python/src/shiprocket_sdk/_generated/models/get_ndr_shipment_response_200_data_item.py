from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_ndr_shipment_response_200_data_item_history_item import GetNdrShipmentResponse200DataItemHistoryItem





T = TypeVar("T", bound="GetNdrShipmentResponse200DataItem")



@_attrs_define
class GetNdrShipmentResponse200DataItem:
    """ 
        Attributes:
            id (int | str | Unset): Shiprocket order id of the shipment; empty string when missing.
            shipment_id (int | Unset): Shipment id linked to the NDR.
            customer_name (str | Unset): Customer name from the order; 'Not Available' when empty.
            customer_email (str | Unset): Customer email from the order; empty string when missing.
            customer_phone (str | Unset): Customer phone from the order; empty string when missing.
            customer_address (str | Unset):
            customer_address_2 (str | Unset):
            customer_city (str | Unset):
            customer_state (str | Unset):
            customer_pincode (str | Unset):
            payment_status (str | Unset):
            status (str | Unset): Human-readable order status label via get_status('order',...); empty string when order
                status is empty.
            status_code (int | str | Unset): Raw order status code; empty string when missing.
            payment_method (str | Unset): Payment method; 'N/A' when empty.
            created_at (str | Unset): Shipment created date formatted 'j M Y, h:i A'; empty string when missing.
            reason (str | Unset): The delivery-failure reason recorded by the courier, as a label. Empty when the courier
                reason has no Shiprocket label yet.
            attempts (int | Unset): Number of delivery attempts.
            ndr_raised_at (str | Unset): Timestamp the NDR was raised.
            courier (str | Unset): Courier name.
            awb_code (str | Unset):
            escalation_status (str | Unset): Status of the escalation raised on this NDR, or `N/A` when none was raised.
            product_name (str | Unset): Comma-joined product names.
            product_price (float | str | Unset): Order total; empty string when missing.
            shipment_channel_id (int | str | Unset): Shipment channel id; empty string when missing.
            history (list[GetNdrShipmentResponse200DataItemHistoryItem] | Unset): NDR action history (plain array, one entry
                per action).
            delivered_date (str | Unset): Shipment delivered date; empty string when not delivered.
            channel_order_id (str | Unset): Channel order id.
            channel_name (str | Unset): Channel name.
            channel_sku (str | Unset): Comma-joined channel SKUs of ordered products.
            master_sku (str | Unset): Comma-joined master SKUs of ordered products.
            product_qty (str | Unset): Comma-joined ordered quantities.
            cancellation_reason (str | Unset): NDR comments when the shipment status is CANCELLATION_REQUESTED (16), else
                empty string.
     """

    id: int | str | Unset = UNSET
    shipment_id: int | Unset = UNSET
    customer_name: str | Unset = UNSET
    customer_email: str | Unset = UNSET
    customer_phone: str | Unset = UNSET
    customer_address: str | Unset = UNSET
    customer_address_2: str | Unset = UNSET
    customer_city: str | Unset = UNSET
    customer_state: str | Unset = UNSET
    customer_pincode: str | Unset = UNSET
    payment_status: str | Unset = UNSET
    status: str | Unset = UNSET
    status_code: int | str | Unset = UNSET
    payment_method: str | Unset = UNSET
    created_at: str | Unset = UNSET
    reason: str | Unset = UNSET
    attempts: int | Unset = UNSET
    ndr_raised_at: str | Unset = UNSET
    courier: str | Unset = UNSET
    awb_code: str | Unset = UNSET
    escalation_status: str | Unset = UNSET
    product_name: str | Unset = UNSET
    product_price: float | str | Unset = UNSET
    shipment_channel_id: int | str | Unset = UNSET
    history: list[GetNdrShipmentResponse200DataItemHistoryItem] | Unset = UNSET
    delivered_date: str | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    channel_name: str | Unset = UNSET
    channel_sku: str | Unset = UNSET
    master_sku: str | Unset = UNSET
    product_qty: str | Unset = UNSET
    cancellation_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_ndr_shipment_response_200_data_item_history_item import GetNdrShipmentResponse200DataItemHistoryItem # noqa: PLC0415
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        shipment_id = self.shipment_id

        customer_name = self.customer_name

        customer_email = self.customer_email

        customer_phone = self.customer_phone

        customer_address = self.customer_address

        customer_address_2 = self.customer_address_2

        customer_city = self.customer_city

        customer_state = self.customer_state

        customer_pincode = self.customer_pincode

        payment_status = self.payment_status

        status = self.status

        status_code: int | str | Unset
        if isinstance(self.status_code, Unset):
            status_code = UNSET
        else:
            status_code = self.status_code

        payment_method = self.payment_method

        created_at = self.created_at

        reason = self.reason

        attempts = self.attempts

        ndr_raised_at = self.ndr_raised_at

        courier = self.courier

        awb_code = self.awb_code

        escalation_status = self.escalation_status

        product_name = self.product_name

        product_price: float | str | Unset
        if isinstance(self.product_price, Unset):
            product_price = UNSET
        else:
            product_price = self.product_price

        shipment_channel_id: int | str | Unset
        if isinstance(self.shipment_channel_id, Unset):
            shipment_channel_id = UNSET
        else:
            shipment_channel_id = self.shipment_channel_id

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)



        delivered_date = self.delivered_date

        channel_order_id = self.channel_order_id

        channel_name = self.channel_name

        channel_sku = self.channel_sku

        master_sku = self.master_sku

        product_qty = self.product_qty

        cancellation_reason = self.cancellation_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if customer_name is not UNSET:
            field_dict["customer_name"] = customer_name
        if customer_email is not UNSET:
            field_dict["customer_email"] = customer_email
        if customer_phone is not UNSET:
            field_dict["customer_phone"] = customer_phone
        if customer_address is not UNSET:
            field_dict["customer_address"] = customer_address
        if customer_address_2 is not UNSET:
            field_dict["customer_address_2"] = customer_address_2
        if customer_city is not UNSET:
            field_dict["customer_city"] = customer_city
        if customer_state is not UNSET:
            field_dict["customer_state"] = customer_state
        if customer_pincode is not UNSET:
            field_dict["customer_pincode"] = customer_pincode
        if payment_status is not UNSET:
            field_dict["payment_status"] = payment_status
        if status is not UNSET:
            field_dict["status"] = status
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if ndr_raised_at is not UNSET:
            field_dict["ndr_raised_at"] = ndr_raised_at
        if courier is not UNSET:
            field_dict["courier"] = courier
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if escalation_status is not UNSET:
            field_dict["escalation_status"] = escalation_status
        if product_name is not UNSET:
            field_dict["product_name"] = product_name
        if product_price is not UNSET:
            field_dict["product_price"] = product_price
        if shipment_channel_id is not UNSET:
            field_dict["shipment_channel_id"] = shipment_channel_id
        if history is not UNSET:
            field_dict["history"] = history
        if delivered_date is not UNSET:
            field_dict["delivered_date"] = delivered_date
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name
        if channel_sku is not UNSET:
            field_dict["channel_sku"] = channel_sku
        if master_sku is not UNSET:
            field_dict["master_sku"] = master_sku
        if product_qty is not UNSET:
            field_dict["product_qty"] = product_qty
        if cancellation_reason is not UNSET:
            field_dict["cancellation_reason"] = cancellation_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_ndr_shipment_response_200_data_item_history_item import GetNdrShipmentResponse200DataItemHistoryItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        shipment_id = d.pop("shipment_id", UNSET)

        customer_name = d.pop("customer_name", UNSET)

        customer_email = d.pop("customer_email", UNSET)

        customer_phone = d.pop("customer_phone", UNSET)

        customer_address = d.pop("customer_address", UNSET)

        customer_address_2 = d.pop("customer_address_2", UNSET)

        customer_city = d.pop("customer_city", UNSET)

        customer_state = d.pop("customer_state", UNSET)

        customer_pincode = d.pop("customer_pincode", UNSET)

        payment_status = d.pop("payment_status", UNSET)

        status = d.pop("status", UNSET)

        def _parse_status_code(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        status_code = _parse_status_code(d.pop("status_code", UNSET))


        payment_method = d.pop("payment_method", UNSET)

        created_at = d.pop("created_at", UNSET)

        reason = d.pop("reason", UNSET)

        attempts = d.pop("attempts", UNSET)

        ndr_raised_at = d.pop("ndr_raised_at", UNSET)

        courier = d.pop("courier", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        escalation_status = d.pop("escalation_status", UNSET)

        product_name = d.pop("product_name", UNSET)

        def _parse_product_price(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        product_price = _parse_product_price(d.pop("product_price", UNSET))


        def _parse_shipment_channel_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        shipment_channel_id = _parse_shipment_channel_id(d.pop("shipment_channel_id", UNSET))


        _history = d.pop("history", UNSET)
        history: list[GetNdrShipmentResponse200DataItemHistoryItem] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = GetNdrShipmentResponse200DataItemHistoryItem.from_dict(history_item_data)



                history.append(history_item)


        delivered_date = d.pop("delivered_date", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        channel_name = d.pop("channel_name", UNSET)

        channel_sku = d.pop("channel_sku", UNSET)

        master_sku = d.pop("master_sku", UNSET)

        product_qty = d.pop("product_qty", UNSET)

        cancellation_reason = d.pop("cancellation_reason", UNSET)

        get_ndr_shipment_response_200_data_item = cls(
            id=id,
            shipment_id=shipment_id,
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            customer_address=customer_address,
            customer_address_2=customer_address_2,
            customer_city=customer_city,
            customer_state=customer_state,
            customer_pincode=customer_pincode,
            payment_status=payment_status,
            status=status,
            status_code=status_code,
            payment_method=payment_method,
            created_at=created_at,
            reason=reason,
            attempts=attempts,
            ndr_raised_at=ndr_raised_at,
            courier=courier,
            awb_code=awb_code,
            escalation_status=escalation_status,
            product_name=product_name,
            product_price=product_price,
            shipment_channel_id=shipment_channel_id,
            history=history,
            delivered_date=delivered_date,
            channel_order_id=channel_order_id,
            channel_name=channel_name,
            channel_sku=channel_sku,
            master_sku=master_sku,
            product_qty=product_qty,
            cancellation_reason=cancellation_reason,
        )


        get_ndr_shipment_response_200_data_item.additional_properties = d
        return get_ndr_shipment_response_200_data_item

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
