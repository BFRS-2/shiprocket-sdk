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
  from ..models.return_order_item import ReturnOrderItem





T = TypeVar("T", bound="CreateReturnOrderBody")



@_attrs_define
class CreateReturnOrderBody:
    """ 
        Attributes:
            order_id (str): The order id you want to specify to the return order. Max char: 50. It cannot start with ?, ! or
                = and cannot contain + \\ , * ^ %. If the id already exists, the existing return order is returned instead of
                creating a new one.
            order_date (datetime.date): The date of order creation in yyyy-mm-dd format. Time is an additional option. The
                date cannot be more than 6 months before today.
            pickup_customer_name (str): Customer first name at the pickup (return origin) address.
            pickup_address (str): The customer's primary address (where the return is picked up). Required; 2 to 190
                characters, and line 1 and line 2 together may not exceed 190 characters.
            pickup_city (str): The customer's city name. Required; max 30 characters.
            pickup_state (str): Pickup state.
            pickup_country (str): Customer's country name. Required. For India the pincode must be a 6-digit number.
            pickup_pincode (str): Pickup postal code; 6 numeric digits (>=100000) when pickup_country is India, otherwise up
                to 20 characters.
            pickup_email (str): Customer's email address.
            pickup_phone (str): Customer's phone number. Required; exactly 10 digits.
            shipping_customer_name (str): The name of the seller (contact person) the package is shipped back to. Required.
            shipping_address (str): The address the package is shipped to (your return address). Required; 3 to 190
                characters, and line 1 and line 2 together may not exceed 190 characters.
            shipping_city (str): The shipping address city. Required; max 30 characters.
            shipping_country (str): The shipping address country. Required. For India the pincode must be a 6-digit number.
            shipping_pincode (str): The shipping pincode. Required: a 6-digit number (100000 or more) for India, up to 20
                characters for other countries.
            shipping_state (str): Shipping address state. Required.
            shipping_phone (str): Phone no. of the seller contact the package is shipped to. Required; exactly 10 digits.
            order_items (list[ReturnOrderItem]): Items being returned.
            payment_method (str): The method of payment. This should always be prepaid. Required.
            sub_total (float): Calculated sub total amount in Rupee after deductions. Required; numeric.
            length (float): The length of the shipment in cms. Required; at least 0.5. Two sides of 1 cm are rejected
                ('Dimension cannot be less than 1x1x1').
            breadth (float): The breadth of the shipment in cms. Required; at least 0.5.
            height (float): The height of the shipment in cms. Required; at least 0.5.
            weight (float): The shipment weight in kgs. Required; more than 0.
            channel_id (int | Unset): Id of the desired channel where the order is to be placed. 'Custom' channel id is
                selected in case parameter is not filled.
            pickup_last_name (str | Unset): Customer last name at the pickup address.
            company_name (str | Unset):
            pickup_address_2 (str | Unset): Additional customer address details. Max 190 characters (line 1 and line 2
                together).
            pickup_isd_code (str | Unset): ISD code of the customer's phone number, for example 91.
            shipping_last_name (str | Unset): The last name of the seller contact.
            shipping_address_2 (str | Unset): Further shipping address details. Max 190 characters (line 1 and line 2
                together).
            shipping_email (str | Unset): The email of the seller the package is shipped to. Defaults to
                noreply@shiprocket.com when empty.
            shipping_isd_code (str | Unset): ISD code of the seller contact's phone number, for example 91.
            total_discount (float | Unset): The total discount amount in Rupee.
            existing_order_id (int | Unset): Shiprocket id of the forward order this return belongs to. Optional; when sent
                it is stored as the return's forward-order link.
            shipping_charges (float | Unset): Shipping charges. Rounded to 2 decimal places when stored.
            giftwrap_charges (float | Unset): Gift wrap charges. Rounded to 2 decimal places when stored.
            transaction_charges (float | Unset): Transaction charges. Rounded to 2 decimal places when stored.
            return_reason (str | Unset): Reason for the return. Send the reason name exactly as listed by Shiprocket (case-
                insensitive), not a numeric id. An unknown value returns 400 with the accepted list.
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
    pickup_customer_name: str
    pickup_address: str
    pickup_city: str
    pickup_state: str
    pickup_country: str
    pickup_pincode: str
    pickup_email: str
    pickup_phone: str
    shipping_customer_name: str
    shipping_address: str
    shipping_city: str
    shipping_country: str
    shipping_pincode: str
    shipping_state: str
    shipping_phone: str
    order_items: list[ReturnOrderItem]
    payment_method: str
    sub_total: float
    length: float
    breadth: float
    height: float
    weight: float
    channel_id: int | Unset = UNSET
    pickup_last_name: str | Unset = UNSET
    company_name: str | Unset = UNSET
    pickup_address_2: str | Unset = UNSET
    pickup_isd_code: str | Unset = UNSET
    shipping_last_name: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    shipping_isd_code: str | Unset = UNSET
    total_discount: float | Unset = UNSET
    existing_order_id: int | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    return_reason: str | Unset = UNSET
    refund_mode: str | Unset = UNSET
    beneficiary_name: str | Unset = UNSET
    account_number: str | Unset = UNSET
    ifsc_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.return_order_item import ReturnOrderItem # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date.isoformat()

        pickup_customer_name = self.pickup_customer_name

        pickup_address = self.pickup_address

        pickup_city = self.pickup_city

        pickup_state = self.pickup_state

        pickup_country = self.pickup_country

        pickup_pincode = self.pickup_pincode

        pickup_email = self.pickup_email

        pickup_phone = self.pickup_phone

        shipping_customer_name = self.shipping_customer_name

        shipping_address = self.shipping_address

        shipping_city = self.shipping_city

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_state = self.shipping_state

        shipping_phone = self.shipping_phone

        order_items = []
        for order_items_item_data in self.order_items:
            order_items_item = order_items_item_data.to_dict()
            order_items.append(order_items_item)



        payment_method = self.payment_method

        sub_total = self.sub_total

        length = self.length

        breadth = self.breadth

        height = self.height

        weight = self.weight

        channel_id = self.channel_id

        pickup_last_name = self.pickup_last_name

        company_name = self.company_name

        pickup_address_2 = self.pickup_address_2

        pickup_isd_code = self.pickup_isd_code

        shipping_last_name = self.shipping_last_name

        shipping_address_2 = self.shipping_address_2

        shipping_email = self.shipping_email

        shipping_isd_code = self.shipping_isd_code

        total_discount = self.total_discount

        existing_order_id = self.existing_order_id

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        transaction_charges = self.transaction_charges

        return_reason = self.return_reason

        refund_mode = self.refund_mode

        beneficiary_name = self.beneficiary_name

        account_number = self.account_number

        ifsc_code = self.ifsc_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_date": order_date,
            "pickup_customer_name": pickup_customer_name,
            "pickup_address": pickup_address,
            "pickup_city": pickup_city,
            "pickup_state": pickup_state,
            "pickup_country": pickup_country,
            "pickup_pincode": pickup_pincode,
            "pickup_email": pickup_email,
            "pickup_phone": pickup_phone,
            "shipping_customer_name": shipping_customer_name,
            "shipping_address": shipping_address,
            "shipping_city": shipping_city,
            "shipping_country": shipping_country,
            "shipping_pincode": shipping_pincode,
            "shipping_state": shipping_state,
            "shipping_phone": shipping_phone,
            "order_items": order_items,
            "payment_method": payment_method,
            "sub_total": sub_total,
            "length": length,
            "breadth": breadth,
            "height": height,
            "weight": weight,
        })
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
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
        if shipping_address_2 is not UNSET:
            field_dict["shipping_address_2"] = shipping_address_2
        if shipping_email is not UNSET:
            field_dict["shipping_email"] = shipping_email
        if shipping_isd_code is not UNSET:
            field_dict["shipping_isd_code"] = shipping_isd_code
        if total_discount is not UNSET:
            field_dict["total_discount"] = total_discount
        if existing_order_id is not UNSET:
            field_dict["existing_order_id"] = existing_order_id
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if transaction_charges is not UNSET:
            field_dict["transaction_charges"] = transaction_charges
        if return_reason is not UNSET:
            field_dict["return_reason"] = return_reason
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
        from ..models.return_order_item import ReturnOrderItem # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = datetime.date.fromisoformat(d.pop("order_date"))




        pickup_customer_name = d.pop("pickup_customer_name")

        pickup_address = d.pop("pickup_address")

        pickup_city = d.pop("pickup_city")

        pickup_state = d.pop("pickup_state")

        pickup_country = d.pop("pickup_country")

        pickup_pincode = d.pop("pickup_pincode")

        pickup_email = d.pop("pickup_email")

        pickup_phone = d.pop("pickup_phone")

        shipping_customer_name = d.pop("shipping_customer_name")

        shipping_address = d.pop("shipping_address")

        shipping_city = d.pop("shipping_city")

        shipping_country = d.pop("shipping_country")

        shipping_pincode = d.pop("shipping_pincode")

        shipping_state = d.pop("shipping_state")

        shipping_phone = d.pop("shipping_phone")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = ReturnOrderItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        payment_method = d.pop("payment_method")

        sub_total = d.pop("sub_total")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        weight = d.pop("weight")

        channel_id = d.pop("channel_id", UNSET)

        pickup_last_name = d.pop("pickup_last_name", UNSET)

        company_name = d.pop("company_name", UNSET)

        pickup_address_2 = d.pop("pickup_address_2", UNSET)

        pickup_isd_code = d.pop("pickup_isd_code", UNSET)

        shipping_last_name = d.pop("shipping_last_name", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        shipping_isd_code = d.pop("shipping_isd_code", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        existing_order_id = d.pop("existing_order_id", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        return_reason = d.pop("return_reason", UNSET)

        refund_mode = d.pop("refund_mode", UNSET)

        beneficiary_name = d.pop("beneficiary_name", UNSET)

        account_number = d.pop("account_number", UNSET)

        ifsc_code = d.pop("ifsc_code", UNSET)

        create_return_order_body = cls(
            order_id=order_id,
            order_date=order_date,
            pickup_customer_name=pickup_customer_name,
            pickup_address=pickup_address,
            pickup_city=pickup_city,
            pickup_state=pickup_state,
            pickup_country=pickup_country,
            pickup_pincode=pickup_pincode,
            pickup_email=pickup_email,
            pickup_phone=pickup_phone,
            shipping_customer_name=shipping_customer_name,
            shipping_address=shipping_address,
            shipping_city=shipping_city,
            shipping_country=shipping_country,
            shipping_pincode=shipping_pincode,
            shipping_state=shipping_state,
            shipping_phone=shipping_phone,
            order_items=order_items,
            payment_method=payment_method,
            sub_total=sub_total,
            length=length,
            breadth=breadth,
            height=height,
            weight=weight,
            channel_id=channel_id,
            pickup_last_name=pickup_last_name,
            company_name=company_name,
            pickup_address_2=pickup_address_2,
            pickup_isd_code=pickup_isd_code,
            shipping_last_name=shipping_last_name,
            shipping_address_2=shipping_address_2,
            shipping_email=shipping_email,
            shipping_isd_code=shipping_isd_code,
            total_discount=total_discount,
            existing_order_id=existing_order_id,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            transaction_charges=transaction_charges,
            return_reason=return_reason,
            refund_mode=refund_mode,
            beneficiary_name=beneficiary_name,
            account_number=account_number,
            ifsc_code=ifsc_code,
        )


        create_return_order_body.additional_properties = d
        return create_return_order_body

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
