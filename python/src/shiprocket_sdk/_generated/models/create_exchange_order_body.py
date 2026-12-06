from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.create_exchange_order_body_order_items_item import CreateExchangeOrderBodyOrderItemsItem
  from ..models.create_exchange_order_body_return_order_items_item import CreateExchangeOrderBodyReturnOrderItemsItem





T = TypeVar("T", bound="CreateExchangeOrderBody")



@_attrs_define
class CreateExchangeOrderBody:
    """ 
        Attributes:
            order_items (list[CreateExchangeOrderBodyOrderItemsItem]): List of items in the order. Required. Each entry
                pairs the original item being returned (sku) with the replacement item being sent (exchange_item_sku).
            buyer_pickup_first_name (str): Buyer first name at the return pickup address.
            buyer_pickup_address (str): Full address of the pickup buyer. Required; 3 to 190 characters.
            buyer_pickup_city (str): City of the pickup buyer. Required; max 30 characters.
            buyer_pickup_state (str): Return pickup state.
            buyer_pickup_country (str): Return pickup country.
            buyer_pickup_phone (str): Return pickup phone; numeric, exactly 10 digits.
            buyer_pickup_pincode (str): Pincode of the pickup address.
            buyer_shipping_first_name (str): Buyer first name for delivering the exchange items (used as billing and
                shipping name).
            buyer_shipping_address (str): Full address of the shipping buyer. Required; 3 to 190 characters.
            buyer_shipping_city (str): City of the shipping buyer. Required; max 30 characters.
            buyer_shipping_state (str): Buyer delivery state.
            buyer_shipping_country (str): Buyer delivery country. When buyer_country is 'india', buyer_shipping_pincode
                becomes mandatory only if this equals 'India'.
            buyer_shipping_phone (str): Buyer delivery phone; numeric, exactly 10 digits.
            buyer_shipping_pincode (str): Pincode of the shipping address. Required; up to 20 characters.
            seller_pickup_location_id (int): ID of one of your active pickup addresses, used as the pickup location of the
                exchange (forward) order.
            seller_shipping_location_id (int): ID of one of your active pickup addresses where the returned items are
                delivered; its name, address, pincode, email and phone are copied into the return order's shipping details.
            exchange_order_id (str): Channel order ID to assign to the new forward (exchange) order. Must not already exist
                as a channel_order_id for the company.
            return_order_id (str): Channel order ID to assign to the new return order. Must not already exist as a
                channel_order_id for the company.
            payment_method (str): Payment method used for the order. Required; the exchange (forward) order is always
                created as Prepaid whatever value you send.
            order_date (datetime.date): Date of order placement (YYYY-MM-DD). Required.
            channel_id (int): ID of an active channel on your account; required (an empty or unknown id is rejected with
                "Channel not found or inactive"). The exchange (forward) and return orders are created under it, and
                forward_order_id (if given) is looked up on it.
            return_reason (int): Return reason ID; must be one of the exchange reasons shown in your panel (invalid IDs are
                rejected with the valid list under error key 'Return Reason ID').
            sub_total (float): Order sub total. Required and numeric, but the service recomputes the stored sub_total from
                the item selling prices.
            exchange_length (float): Exchange (forward) package length (positive, >= 1).
            exchange_breadth (float): Exchange (forward) package breadth (positive, >= 1).
            exchange_height (float): Exchange (forward) package height (positive, >= 1).
            exchange_weight (float): Exchange (forward) package weight (> 0).
            return_length (float): Return package length (positive, >= 1).
            return_breadth (float): Return package breadth (positive, >= 1).
            return_height (float): Return package height (positive, >= 1).
            return_weight (float): Return package weight (> 0).
            buyer_pickup_last_name (str | Unset): Buyer last name at the return pickup address.
            buyer_pickup_email (str | Unset): Buyer email for the return pickup.
            buyer_pickup_address_2 (str | Unset): Additional pickup address details. Max 190 characters.
            buyer_shipping_last_name (str | Unset): Buyer last name for delivering the exchange items.
            buyer_shipping_email (str | Unset): Email of the shipping buyer (valid email format).
            buyer_shipping_address_2 (str | Unset): Additional address details. Max 190 characters.
            existing_order_id (str | Unset):
            shipping_charges (float | Unset): Shipping charges (default 0).
            giftwrap_charges (float | Unset): Gift wrap charges (default 0).
            total_discount (float | Unset): Total order discount.
            transaction_charges (float | Unset): Transaction charges (default 0).
            qc_check (str | Unset):
            forward_order_id (str | Unset): Optional channel order ID of the original forward (non-return) order on
                channel_id for the company. Must exist; the validator then errors with 'Order X is not delivered.' when the
                order's status is DELIVERED (the check is inverted in code), and each order_items SKU must be a product of that
                order. When present, the matched order's internal ID is merged as existing_order_id. Must be an order on
                `channel_id` for your account, and every `order_items[].sku` must exist on it. Currently a forward order in
                DELIVERED status is refused with "Order X is not delivered." (inverted check); do not send this key until that
                is fixed.
            buyer_country (str | Unset): Country of the buyer address, used to pick the pincode rule: send `India` and
                `buyer_shipping_pincode` must be 6 digits. Only chooses the pincode validation; send `India` together with
                `buyer_shipping_country: India`. The address itself uses `buyer_shipping_country`.
            return_order_items (list[CreateExchangeOrderBodyReturnOrderItemsItem] | Unset): The lines coming back on the
                return leg. Not validated, and at present a value you send is replaced by `order_items`, so the return lines
                always equal `order_items`.
     """

    order_items: list[CreateExchangeOrderBodyOrderItemsItem]
    buyer_pickup_first_name: str
    buyer_pickup_address: str
    buyer_pickup_city: str
    buyer_pickup_state: str
    buyer_pickup_country: str
    buyer_pickup_phone: str
    buyer_pickup_pincode: str
    buyer_shipping_first_name: str
    buyer_shipping_address: str
    buyer_shipping_city: str
    buyer_shipping_state: str
    buyer_shipping_country: str
    buyer_shipping_phone: str
    buyer_shipping_pincode: str
    seller_pickup_location_id: int
    seller_shipping_location_id: int
    exchange_order_id: str
    return_order_id: str
    payment_method: str
    order_date: datetime.date
    channel_id: int
    return_reason: int
    sub_total: float
    exchange_length: float
    exchange_breadth: float
    exchange_height: float
    exchange_weight: float
    return_length: float
    return_breadth: float
    return_height: float
    return_weight: float
    buyer_pickup_last_name: str | Unset = UNSET
    buyer_pickup_email: str | Unset = UNSET
    buyer_pickup_address_2: str | Unset = UNSET
    buyer_shipping_last_name: str | Unset = UNSET
    buyer_shipping_email: str | Unset = UNSET
    buyer_shipping_address_2: str | Unset = UNSET
    existing_order_id: str | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    total_discount: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    qc_check: str | Unset = UNSET
    forward_order_id: str | Unset = UNSET
    buyer_country: str | Unset = UNSET
    return_order_items: list[CreateExchangeOrderBodyReturnOrderItemsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_exchange_order_body_order_items_item import CreateExchangeOrderBodyOrderItemsItem # noqa: PLC0415
        from ..models.create_exchange_order_body_return_order_items_item import CreateExchangeOrderBodyReturnOrderItemsItem # noqa: PLC0415
        order_items = []
        for order_items_item_data in self.order_items:
            order_items_item = order_items_item_data.to_dict()
            order_items.append(order_items_item)



        buyer_pickup_first_name = self.buyer_pickup_first_name

        buyer_pickup_address = self.buyer_pickup_address

        buyer_pickup_city = self.buyer_pickup_city

        buyer_pickup_state = self.buyer_pickup_state

        buyer_pickup_country = self.buyer_pickup_country

        buyer_pickup_phone = self.buyer_pickup_phone

        buyer_pickup_pincode = self.buyer_pickup_pincode

        buyer_shipping_first_name = self.buyer_shipping_first_name

        buyer_shipping_address = self.buyer_shipping_address

        buyer_shipping_city = self.buyer_shipping_city

        buyer_shipping_state = self.buyer_shipping_state

        buyer_shipping_country = self.buyer_shipping_country

        buyer_shipping_phone = self.buyer_shipping_phone

        buyer_shipping_pincode = self.buyer_shipping_pincode

        seller_pickup_location_id = self.seller_pickup_location_id

        seller_shipping_location_id = self.seller_shipping_location_id

        exchange_order_id = self.exchange_order_id

        return_order_id = self.return_order_id

        payment_method = self.payment_method

        order_date = self.order_date.isoformat()

        channel_id = self.channel_id

        return_reason = self.return_reason

        sub_total = self.sub_total

        exchange_length = self.exchange_length

        exchange_breadth = self.exchange_breadth

        exchange_height = self.exchange_height

        exchange_weight = self.exchange_weight

        return_length = self.return_length

        return_breadth = self.return_breadth

        return_height = self.return_height

        return_weight = self.return_weight

        buyer_pickup_last_name = self.buyer_pickup_last_name

        buyer_pickup_email = self.buyer_pickup_email

        buyer_pickup_address_2 = self.buyer_pickup_address_2

        buyer_shipping_last_name = self.buyer_shipping_last_name

        buyer_shipping_email = self.buyer_shipping_email

        buyer_shipping_address_2 = self.buyer_shipping_address_2

        existing_order_id = self.existing_order_id

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        total_discount = self.total_discount

        transaction_charges = self.transaction_charges

        qc_check = self.qc_check

        forward_order_id = self.forward_order_id

        buyer_country = self.buyer_country

        return_order_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.return_order_items, Unset):
            return_order_items = []
            for return_order_items_item_data in self.return_order_items:
                return_order_items_item = return_order_items_item_data.to_dict()
                return_order_items.append(return_order_items_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_items": order_items,
            "buyer_pickup_first_name": buyer_pickup_first_name,
            "buyer_pickup_address": buyer_pickup_address,
            "buyer_pickup_city": buyer_pickup_city,
            "buyer_pickup_state": buyer_pickup_state,
            "buyer_pickup_country": buyer_pickup_country,
            "buyer_pickup_phone": buyer_pickup_phone,
            "buyer_pickup_pincode": buyer_pickup_pincode,
            "buyer_shipping_first_name": buyer_shipping_first_name,
            "buyer_shipping_address": buyer_shipping_address,
            "buyer_shipping_city": buyer_shipping_city,
            "buyer_shipping_state": buyer_shipping_state,
            "buyer_shipping_country": buyer_shipping_country,
            "buyer_shipping_phone": buyer_shipping_phone,
            "buyer_shipping_pincode": buyer_shipping_pincode,
            "seller_pickup_location_id": seller_pickup_location_id,
            "seller_shipping_location_id": seller_shipping_location_id,
            "exchange_order_id": exchange_order_id,
            "return_order_id": return_order_id,
            "payment_method": payment_method,
            "order_date": order_date,
            "channel_id": channel_id,
            "return_reason": return_reason,
            "sub_total": sub_total,
            "exchange_length": exchange_length,
            "exchange_breadth": exchange_breadth,
            "exchange_height": exchange_height,
            "exchange_weight": exchange_weight,
            "return_length": return_length,
            "return_breadth": return_breadth,
            "return_height": return_height,
            "return_weight": return_weight,
        })
        if buyer_pickup_last_name is not UNSET:
            field_dict["buyer_pickup_last_name"] = buyer_pickup_last_name
        if buyer_pickup_email is not UNSET:
            field_dict["buyer_pickup_email"] = buyer_pickup_email
        if buyer_pickup_address_2 is not UNSET:
            field_dict["buyer_pickup_address_2"] = buyer_pickup_address_2
        if buyer_shipping_last_name is not UNSET:
            field_dict["buyer_shipping_last_name"] = buyer_shipping_last_name
        if buyer_shipping_email is not UNSET:
            field_dict["buyer_shipping_email"] = buyer_shipping_email
        if buyer_shipping_address_2 is not UNSET:
            field_dict["buyer_shipping_address_2"] = buyer_shipping_address_2
        if existing_order_id is not UNSET:
            field_dict["existing_order_id"] = existing_order_id
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if total_discount is not UNSET:
            field_dict["total_discount"] = total_discount
        if transaction_charges is not UNSET:
            field_dict["transaction_charges"] = transaction_charges
        if qc_check is not UNSET:
            field_dict["qc_check"] = qc_check
        if forward_order_id is not UNSET:
            field_dict["forward_order_id"] = forward_order_id
        if buyer_country is not UNSET:
            field_dict["buyer_country"] = buyer_country
        if return_order_items is not UNSET:
            field_dict["return_order_items"] = return_order_items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_exchange_order_body_order_items_item import CreateExchangeOrderBodyOrderItemsItem # noqa: PLC0415
        from ..models.create_exchange_order_body_return_order_items_item import CreateExchangeOrderBodyReturnOrderItemsItem # noqa: PLC0415
        d = dict(src_dict)
        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = CreateExchangeOrderBodyOrderItemsItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        buyer_pickup_first_name = d.pop("buyer_pickup_first_name")

        buyer_pickup_address = d.pop("buyer_pickup_address")

        buyer_pickup_city = d.pop("buyer_pickup_city")

        buyer_pickup_state = d.pop("buyer_pickup_state")

        buyer_pickup_country = d.pop("buyer_pickup_country")

        buyer_pickup_phone = d.pop("buyer_pickup_phone")

        buyer_pickup_pincode = d.pop("buyer_pickup_pincode")

        buyer_shipping_first_name = d.pop("buyer_shipping_first_name")

        buyer_shipping_address = d.pop("buyer_shipping_address")

        buyer_shipping_city = d.pop("buyer_shipping_city")

        buyer_shipping_state = d.pop("buyer_shipping_state")

        buyer_shipping_country = d.pop("buyer_shipping_country")

        buyer_shipping_phone = d.pop("buyer_shipping_phone")

        buyer_shipping_pincode = d.pop("buyer_shipping_pincode")

        seller_pickup_location_id = d.pop("seller_pickup_location_id")

        seller_shipping_location_id = d.pop("seller_shipping_location_id")

        exchange_order_id = d.pop("exchange_order_id")

        return_order_id = d.pop("return_order_id")

        payment_method = d.pop("payment_method")

        order_date = datetime.date.fromisoformat(d.pop("order_date"))




        channel_id = d.pop("channel_id")

        return_reason = d.pop("return_reason")

        sub_total = d.pop("sub_total")

        exchange_length = d.pop("exchange_length")

        exchange_breadth = d.pop("exchange_breadth")

        exchange_height = d.pop("exchange_height")

        exchange_weight = d.pop("exchange_weight")

        return_length = d.pop("return_length")

        return_breadth = d.pop("return_breadth")

        return_height = d.pop("return_height")

        return_weight = d.pop("return_weight")

        buyer_pickup_last_name = d.pop("buyer_pickup_last_name", UNSET)

        buyer_pickup_email = d.pop("buyer_pickup_email", UNSET)

        buyer_pickup_address_2 = d.pop("buyer_pickup_address_2", UNSET)

        buyer_shipping_last_name = d.pop("buyer_shipping_last_name", UNSET)

        buyer_shipping_email = d.pop("buyer_shipping_email", UNSET)

        buyer_shipping_address_2 = d.pop("buyer_shipping_address_2", UNSET)

        existing_order_id = d.pop("existing_order_id", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        qc_check = d.pop("qc_check", UNSET)

        forward_order_id = d.pop("forward_order_id", UNSET)

        buyer_country = d.pop("buyer_country", UNSET)

        _return_order_items = d.pop("return_order_items", UNSET)
        return_order_items: list[CreateExchangeOrderBodyReturnOrderItemsItem] | Unset = UNSET
        if _return_order_items is not UNSET:
            return_order_items = []
            for return_order_items_item_data in _return_order_items:
                return_order_items_item = CreateExchangeOrderBodyReturnOrderItemsItem.from_dict(return_order_items_item_data)



                return_order_items.append(return_order_items_item)


        create_exchange_order_body = cls(
            order_items=order_items,
            buyer_pickup_first_name=buyer_pickup_first_name,
            buyer_pickup_address=buyer_pickup_address,
            buyer_pickup_city=buyer_pickup_city,
            buyer_pickup_state=buyer_pickup_state,
            buyer_pickup_country=buyer_pickup_country,
            buyer_pickup_phone=buyer_pickup_phone,
            buyer_pickup_pincode=buyer_pickup_pincode,
            buyer_shipping_first_name=buyer_shipping_first_name,
            buyer_shipping_address=buyer_shipping_address,
            buyer_shipping_city=buyer_shipping_city,
            buyer_shipping_state=buyer_shipping_state,
            buyer_shipping_country=buyer_shipping_country,
            buyer_shipping_phone=buyer_shipping_phone,
            buyer_shipping_pincode=buyer_shipping_pincode,
            seller_pickup_location_id=seller_pickup_location_id,
            seller_shipping_location_id=seller_shipping_location_id,
            exchange_order_id=exchange_order_id,
            return_order_id=return_order_id,
            payment_method=payment_method,
            order_date=order_date,
            channel_id=channel_id,
            return_reason=return_reason,
            sub_total=sub_total,
            exchange_length=exchange_length,
            exchange_breadth=exchange_breadth,
            exchange_height=exchange_height,
            exchange_weight=exchange_weight,
            return_length=return_length,
            return_breadth=return_breadth,
            return_height=return_height,
            return_weight=return_weight,
            buyer_pickup_last_name=buyer_pickup_last_name,
            buyer_pickup_email=buyer_pickup_email,
            buyer_pickup_address_2=buyer_pickup_address_2,
            buyer_shipping_last_name=buyer_shipping_last_name,
            buyer_shipping_email=buyer_shipping_email,
            buyer_shipping_address_2=buyer_shipping_address_2,
            existing_order_id=existing_order_id,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            total_discount=total_discount,
            transaction_charges=transaction_charges,
            qc_check=qc_check,
            forward_order_id=forward_order_id,
            buyer_country=buyer_country,
            return_order_items=return_order_items,
        )


        create_exchange_order_body.additional_properties = d
        return create_exchange_order_body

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
