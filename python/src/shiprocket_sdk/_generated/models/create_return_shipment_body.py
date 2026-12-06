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
  from ..models.create_return_shipment_body_order_items_item import CreateReturnShipmentBodyOrderItemsItem





T = TypeVar("T", bound="CreateReturnShipmentBody")



@_attrs_define
class CreateReturnShipmentBody:
    """ 
        Attributes:
            order_id (str): The order id you want to specify to the return order. Max char: 50. It cannot start with ?, ! or
                = and cannot contain + \\ , * ^ %. If the id already exists, the existing return order is returned instead of
                creating a new one.
            order_date (datetime.date): The date of order creation in yyyy-mm-dd format. Time is an additional option. The
                date cannot be more than 6 months before today.
            payment_method (str): The method of payment. This should always be prepaid. Required.
            pickup_customer_name (str): Customer (pickup) first name.
            pickup_email (str): Customer's email address.
            pickup_address (str): The customer's primary address (where the return is picked up). Required; 2 to 190
                characters, and line 1 and line 2 together may not exceed 190 characters.
            pickup_city (str): The customer's city name. Required; max 30 characters.
            pickup_state (str): Pickup state.
            pickup_country (str): Customer's country name. Required. For India the pincode must be a 6-digit number.
            pickup_pincode (str): Pincode of the customer address. Required: a 6-digit number (100000 or more) for India, up
                to 20 characters for other countries.
            pickup_phone (str): Customer's phone number. Required; exactly 10 digits.
            shipping_customer_name (str): The name of the seller (contact person) the package is shipped back to. Required.
            shipping_email (str): The email of the seller the package is shipped to. Required; when empty the API uses
                noreply@shiprocket.com.
            shipping_address (str): The address the package is shipped to (your return address). Required; 3 to 190
                characters, and line 1 and line 2 together may not exceed 190 characters.
            shipping_city (str): The shipping address city. Required; max 30 characters.
            shipping_state (str): Shipping address state. Required.
            shipping_country (str): The shipping address country. Required. For India the pincode must be a 6-digit number.
            shipping_pincode (str): The shipping pincode. Required: a 6-digit number (100000 or more) for India, up to 20
                characters for other countries.
            shipping_phone (str): Phone no. of the seller contact the package is shipped to. Required; exactly 10 digits.
            order_items (list[CreateReturnShipmentBodyOrderItemsItem]): Items being returned.
            sub_total (float): Calculated sub total amount in Rupee after deductions. Required; numeric.
            length (float): The length of the shipment in cms. Required; at least 0.5.
            breadth (float): The breadth of the shipment in cms. Required; at least 0.5.
            height (float): The height of the shipment in cms. Required; at least 0.5.
            weight (float): The shipment weight in kgs. Required; more than 0.
            forward_order_id (str | Unset): channel_order_id of the delivered forward order to create the return against.
                Must be an existing, non-cancelled forward order on your account; its buyer address, items and dimensions pre-
                fill the return (any field you send wins), and only forward_order_id and order_id are then validated as
                required. The forward order may also have to be DELIVERED, depending on your account settings.
            channel_id (int | Unset): Id of the desired channel where the order is to be placed. 'Custom' channel id is
                selected in case parameter is not filled.
            existing_order_id (str | Unset): When set alongside forward_order_id, skips the forward-order mapping validation
                branch. Normally do not send it; the wrapper fills it from `forward_order_id` on accounts with forward-order
                mapping enabled.
            pickup_last_name (str | Unset): Customer (pickup) last name.
            company_name (str | Unset): Name of the company.
            pickup_address_2 (str | Unset): Additional customer address details. Max 190 characters (line 1 and line 2
                together).
            pickup_isd_code (str | Unset): ISD code of the pickup phone number.
            shipping_last_name (str | Unset): The last name of the seller contact.
            shipping_isd_code (str | Unset): ISD code of the delivery phone number.
            shipping_address_2 (str | Unset): Further shipping address details. Max 190 characters (line 1 and line 2
                together).
            shipping_charges (float | Unset): Shipping charges. Rounded to 2 decimal places when stored.
            giftwrap_charges (float | Unset): Gift wrap charges. Rounded to 2 decimal places when stored.
            total_discount (float | Unset): The total discount amount in Rupee.
            transaction_charges (float | Unset): Transaction charges. Rounded to 2 decimal places when stored.
            return_reason (str | Unset): Return reason (id from return_reasons for internal web requests; free string
                required for Havells marketplace-shipped returns). Send the reason name exactly as listed by Shiprocket (case-
                insensitive), not a numeric id; an unknown value returns 400 with the accepted list.
            request_pickup (int | Unset): Request courier pickup after AWB assignment. Defaults to true; send false to skip
                the pickup request.
            ewaybill_no (str | Unset): E-way bill number to store against the return shipment. 12 digits. Send
                `ewaybill_invoice` and `ewaybill_url` (downloadable URLs) with it; the 12-digit format is not validated on
                returns.
            refund_mode (str | Unset): How the buyer is refunded. Send one of the refund modes the return API accepts; an
                unknown value is refused with a 400 that lists the accepted modes. Accepted values: `store_credit`,
                `source_account`, `bank_account`, `upi`, `payout_link`. `bank_account` also needs `beneficiary_name`,
                `account_number` and `ifsc_code`.
            beneficiary_name (str | Unset): Name on the bank account the refund is paid into. Required when the refund mode
                is a bank transfer.
            account_number (str | Unset): Bank account number the refund is paid into. Required only with `refund_mode:
                bank_account`; the length is not validated.
            ifsc_code (str | Unset): IFSC of the branch holding the refund account, 11 characters. It must be a code
                Shiprocket knows. Must match an IFSC in Shiprocket's bank master; only required with `refund_mode:
                bank_account`.
     """

    order_id: str
    order_date: datetime.date
    payment_method: str
    pickup_customer_name: str
    pickup_email: str
    pickup_address: str
    pickup_city: str
    pickup_state: str
    pickup_country: str
    pickup_pincode: str
    pickup_phone: str
    shipping_customer_name: str
    shipping_email: str
    shipping_address: str
    shipping_city: str
    shipping_state: str
    shipping_country: str
    shipping_pincode: str
    shipping_phone: str
    order_items: list[CreateReturnShipmentBodyOrderItemsItem]
    sub_total: float
    length: float
    breadth: float
    height: float
    weight: float
    forward_order_id: str | Unset = UNSET
    channel_id: int | Unset = UNSET
    existing_order_id: str | Unset = UNSET
    pickup_last_name: str | Unset = UNSET
    company_name: str | Unset = UNSET
    pickup_address_2: str | Unset = UNSET
    pickup_isd_code: str | Unset = UNSET
    shipping_last_name: str | Unset = UNSET
    shipping_isd_code: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    total_discount: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    return_reason: str | Unset = UNSET
    request_pickup: int | Unset = UNSET
    ewaybill_no: str | Unset = UNSET
    refund_mode: str | Unset = UNSET
    beneficiary_name: str | Unset = UNSET
    account_number: str | Unset = UNSET
    ifsc_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_return_shipment_body_order_items_item import CreateReturnShipmentBodyOrderItemsItem # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date.isoformat()

        payment_method = self.payment_method

        pickup_customer_name = self.pickup_customer_name

        pickup_email = self.pickup_email

        pickup_address = self.pickup_address

        pickup_city = self.pickup_city

        pickup_state = self.pickup_state

        pickup_country = self.pickup_country

        pickup_pincode = self.pickup_pincode

        pickup_phone = self.pickup_phone

        shipping_customer_name = self.shipping_customer_name

        shipping_email = self.shipping_email

        shipping_address = self.shipping_address

        shipping_city = self.shipping_city

        shipping_state = self.shipping_state

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_phone = self.shipping_phone

        order_items = []
        for order_items_item_data in self.order_items:
            order_items_item = order_items_item_data.to_dict()
            order_items.append(order_items_item)



        sub_total = self.sub_total

        length = self.length

        breadth = self.breadth

        height = self.height

        weight = self.weight

        forward_order_id = self.forward_order_id

        channel_id = self.channel_id

        existing_order_id = self.existing_order_id

        pickup_last_name = self.pickup_last_name

        company_name = self.company_name

        pickup_address_2 = self.pickup_address_2

        pickup_isd_code = self.pickup_isd_code

        shipping_last_name = self.shipping_last_name

        shipping_isd_code = self.shipping_isd_code

        shipping_address_2 = self.shipping_address_2

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        total_discount = self.total_discount

        transaction_charges = self.transaction_charges

        return_reason = self.return_reason

        request_pickup = self.request_pickup

        ewaybill_no = self.ewaybill_no

        refund_mode = self.refund_mode

        beneficiary_name = self.beneficiary_name

        account_number = self.account_number

        ifsc_code = self.ifsc_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_date": order_date,
            "payment_method": payment_method,
            "pickup_customer_name": pickup_customer_name,
            "pickup_email": pickup_email,
            "pickup_address": pickup_address,
            "pickup_city": pickup_city,
            "pickup_state": pickup_state,
            "pickup_country": pickup_country,
            "pickup_pincode": pickup_pincode,
            "pickup_phone": pickup_phone,
            "shipping_customer_name": shipping_customer_name,
            "shipping_email": shipping_email,
            "shipping_address": shipping_address,
            "shipping_city": shipping_city,
            "shipping_state": shipping_state,
            "shipping_country": shipping_country,
            "shipping_pincode": shipping_pincode,
            "shipping_phone": shipping_phone,
            "order_items": order_items,
            "sub_total": sub_total,
            "length": length,
            "breadth": breadth,
            "height": height,
            "weight": weight,
        })
        if forward_order_id is not UNSET:
            field_dict["forward_order_id"] = forward_order_id
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if existing_order_id is not UNSET:
            field_dict["existing_order_id"] = existing_order_id
        if pickup_last_name is not UNSET:
            field_dict["pickup_last_name"] = pickup_last_name
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if pickup_address_2 is not UNSET:
            field_dict["pickup_address_2"] = pickup_address_2
        if pickup_isd_code is not UNSET:
            field_dict["pickup_isd_code"] = pickup_isd_code
        if shipping_last_name is not UNSET:
            field_dict["shipping_last_name"] = shipping_last_name
        if shipping_isd_code is not UNSET:
            field_dict["shipping_isd_code"] = shipping_isd_code
        if shipping_address_2 is not UNSET:
            field_dict["shipping_address_2"] = shipping_address_2
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if total_discount is not UNSET:
            field_dict["total_discount"] = total_discount
        if transaction_charges is not UNSET:
            field_dict["transaction_charges"] = transaction_charges
        if return_reason is not UNSET:
            field_dict["return_reason"] = return_reason
        if request_pickup is not UNSET:
            field_dict["request_pickup"] = request_pickup
        if ewaybill_no is not UNSET:
            field_dict["ewaybill_no"] = ewaybill_no
        if refund_mode is not UNSET:
            field_dict["refund_mode"] = refund_mode
        if beneficiary_name is not UNSET:
            field_dict["beneficiary_name"] = beneficiary_name
        if account_number is not UNSET:
            field_dict["account_number"] = account_number
        if ifsc_code is not UNSET:
            field_dict["ifsc_code"] = ifsc_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_return_shipment_body_order_items_item import CreateReturnShipmentBodyOrderItemsItem # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = datetime.date.fromisoformat(d.pop("order_date"))




        payment_method = d.pop("payment_method")

        pickup_customer_name = d.pop("pickup_customer_name")

        pickup_email = d.pop("pickup_email")

        pickup_address = d.pop("pickup_address")

        pickup_city = d.pop("pickup_city")

        pickup_state = d.pop("pickup_state")

        pickup_country = d.pop("pickup_country")

        pickup_pincode = d.pop("pickup_pincode")

        pickup_phone = d.pop("pickup_phone")

        shipping_customer_name = d.pop("shipping_customer_name")

        shipping_email = d.pop("shipping_email")

        shipping_address = d.pop("shipping_address")

        shipping_city = d.pop("shipping_city")

        shipping_state = d.pop("shipping_state")

        shipping_country = d.pop("shipping_country")

        shipping_pincode = d.pop("shipping_pincode")

        shipping_phone = d.pop("shipping_phone")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = CreateReturnShipmentBodyOrderItemsItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        sub_total = d.pop("sub_total")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        weight = d.pop("weight")

        forward_order_id = d.pop("forward_order_id", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        existing_order_id = d.pop("existing_order_id", UNSET)

        pickup_last_name = d.pop("pickup_last_name", UNSET)

        company_name = d.pop("company_name", UNSET)

        pickup_address_2 = d.pop("pickup_address_2", UNSET)

        pickup_isd_code = d.pop("pickup_isd_code", UNSET)

        shipping_last_name = d.pop("shipping_last_name", UNSET)

        shipping_isd_code = d.pop("shipping_isd_code", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        return_reason = d.pop("return_reason", UNSET)

        request_pickup = d.pop("request_pickup", UNSET)

        ewaybill_no = d.pop("ewaybill_no", UNSET)

        refund_mode = d.pop("refund_mode", UNSET)

        beneficiary_name = d.pop("beneficiary_name", UNSET)

        account_number = d.pop("account_number", UNSET)

        ifsc_code = d.pop("ifsc_code", UNSET)

        create_return_shipment_body = cls(
            order_id=order_id,
            order_date=order_date,
            payment_method=payment_method,
            pickup_customer_name=pickup_customer_name,
            pickup_email=pickup_email,
            pickup_address=pickup_address,
            pickup_city=pickup_city,
            pickup_state=pickup_state,
            pickup_country=pickup_country,
            pickup_pincode=pickup_pincode,
            pickup_phone=pickup_phone,
            shipping_customer_name=shipping_customer_name,
            shipping_email=shipping_email,
            shipping_address=shipping_address,
            shipping_city=shipping_city,
            shipping_state=shipping_state,
            shipping_country=shipping_country,
            shipping_pincode=shipping_pincode,
            shipping_phone=shipping_phone,
            order_items=order_items,
            sub_total=sub_total,
            length=length,
            breadth=breadth,
            height=height,
            weight=weight,
            forward_order_id=forward_order_id,
            channel_id=channel_id,
            existing_order_id=existing_order_id,
            pickup_last_name=pickup_last_name,
            company_name=company_name,
            pickup_address_2=pickup_address_2,
            pickup_isd_code=pickup_isd_code,
            shipping_last_name=shipping_last_name,
            shipping_isd_code=shipping_isd_code,
            shipping_address_2=shipping_address_2,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            total_discount=total_discount,
            transaction_charges=transaction_charges,
            return_reason=return_reason,
            request_pickup=request_pickup,
            ewaybill_no=ewaybill_no,
            refund_mode=refund_mode,
            beneficiary_name=beneficiary_name,
            account_number=account_number,
            ifsc_code=ifsc_code,
        )


        create_return_shipment_body.additional_properties = d
        return create_return_shipment_body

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
