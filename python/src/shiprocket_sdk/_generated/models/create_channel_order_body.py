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
  from ..models.channel_order_item import ChannelOrderItem





T = TypeVar("T", bound="CreateChannelOrderBody")



@_attrs_define
class CreateChannelOrderBody:
    """ 
        Attributes:
            order_id (str): The order id you want to specify to the order. Max char: 50. It cannot start with ?, ! or = and
                cannot contain + \\ , * ^ %. It must be unique on your account: an order_id that already belongs to another
                order is refused, unless that order is an ad-hoc order. (Avoid passing character values as this contradicts some
                other API calls).
            order_date (str): The date of order creation in yyyy-mm-dd format. Time is an additional option. The date cannot
                be more than 6 months before today.
            channel_id (int): The id of the specific channel to be selected. Required; must be an active custom or linked
                channel of your account.
            billing_customer_name (str): First name of the customer who is billed. Required; letters and spaces only.
            billing_last_name (str): Last name of the billed customer. Required key; the value may be empty. Only letters
                and spaces are allowed.
            billing_address (str): Primary address of the billed customer. Min char: 3, max 80.
            billing_city (str): Billing address city. Max char: 30. Required; letters, digits and spaces only.
            billing_pincode (str): Pincode of the billing address. For India: required, a 6-digit number (100000 or more).
                For other countries: required when the country uses postcodes.
            billing_state (str): Billing address state. Required when the billing country is India.
            billing_country (str): Billing address country. Required.
            billing_email (str): Email address of the billed customer.
            billing_phone (str): Phone number of the billed customer. Required; exactly 10 digits for India, numeric for
                other countries.
            shipping_is_billing (bool): Whether the shipping address is the same as billing address. 1 or 'true' for yes and
                0 or 'false' for no. Required. When it is 0/false the shipping name, phone, address, city, country (and state
                and pincode for India) become required.
            order_items (list[ChannelOrderItem]): Array containing further fields. Required; the same SKU cannot be
                repeated.
            payment_method (str): The method of payment. Can be either COD (Cash on delivery) Or Prepaid. Required.
            sub_total (float): Calculated sub total amount in Rupee. Required. For international orders the grand total (sub
                total plus charges minus discount) must be greater than zero.
            length (float): The length of the package in cms. Required; must be at least 0.5.
            breadth (float): The breadth of the package in cms. Required; must be at least 0.5.
            height (float): The height of the package in cms. Required; must be at least 0.5.
            weight (float): The weight of the package in kgs. Required; must be more than 0.
            pickup_location (str | Unset): The name of the pickup location added in your Shiprocket account. This cannot be
                a new location. The default pickup location is selected in case the parameter is not filled.
            comment (str | Unset): Free-text comment. To add a 'From' field to the shipment, enter the name in the format
                'Reseller: [name]'.
            billing_address_2 (str | Unset): Further address details of the billed customer. Max 80 characters.
            shipping_customer_name (str | Unset): Name of the customer the order is shipped to. Required in case billing is
                not same as shipping; letters and spaces only.
            shipping_last_name (str | Unset): Last name of the shipping customer; letters and spaces only.
            shipping_address (str | Unset): Address of the Shipping customer. Required in case billing is not same as
                shipping; 3 to 80 characters.
            shipping_address_2 (str | Unset): Further address details of shipping customer. Max 80 characters.
            shipping_city (str | Unset): Shipping address city. Required in case billing is not same as shipping; max 30
                characters, letters, digits and spaces only.
            shipping_pincode (str | Unset): Shipping address pincode. Required in case billing is not same as shipping: a
                6-digit number (100000 or more) for India; for other countries required when the country uses postcodes.
            shipping_country (str | Unset): Shipping address country. Required in case billing is not same as shipping.
            shipping_state (str | Unset): Shipping address state. Required in case billing is not same as shipping and the
                shipping country is India.
            shipping_email (str | Unset): Email of the shipping customer. Required when the shipping address is not the same
                as the billing address.
            shipping_phone (str | Unset): Phone no. of the shipping customer. Required in case billing is not same as
                shipping: 10 digits for India, numeric for other countries.
            shipping_charges (float | Unset): Shipping charges if any in Rupee.
            giftwrap_charges (float | Unset): Giftwrap charges if any in Rupee.
            transaction_charges (float | Unset): Transaction charges if any in Rupee.
            total_discount (float | Unset): The total discount amount in Rupee.
            billing_country_iso (str | Unset): Optional ISO alpha-2 code of the billing country, used to look up postcode
                requirements for non-India countries.
            shipping_country_iso (str | Unset): Optional ISO alpha-2 code of the shipping country, used to look up postcode
                requirements. Send it only with a valid, non-empty code: when present it overrides `shipping_country` for the
                stored delivery country, and an unknown code stores an empty country.
            seller_cod_charge (float | Unset): COD charge levied by the seller. Added to the order total. Recorded as a COD
                charge line only when payment_method is COD; for prepaid orders it is ignored beyond the total.
            shipping_mode (str | Unset): Optional shipping mode kept with the order after creation. Use `surface` or
                `express`. The value is stored exactly as you send it, and that is what you read back.
            pickup_location_id (int | Unset): Id of the pickup location to book the order from. Used only when
                `pickup_location` is not sent or does not resolve to an active address; the id must belong to your account.
            order_type (str | Unset): Whether the order carries essential goods. Accepted values: `essentials` (or `1`) and
                `non essentials` (or `0`), compared case-insensitively; any other value is stored as empty. Not validated on
                this operation.
            invoice_number (str | Unset): Your invoice number for the shipment. For international orders the number must be
                unique across your account; a duplicate is kept on the order but not applied to the shipment.
            order_tag (str | Unset): Tag saved on the order. A value containing `ondc` marks the order as an ONDC order.
            is_insurance_opt (bool | Unset): Opt the shipment in to insurance. Honoured only when the order value is within
                the insurable range. Not applicable to multi-drop orders. May depend on your account settings.
            is_document (bool | Unset): Marks the shipment as a document. When true, `sub_total` is capped at the document
                order limit (250 by default). May depend on your account settings.
            cod_charges (float | Unset): Cash-on-delivery charge collected from the buyer; added to the order total.
            reseller_name (str | Unset): Reseller name shown on the shipment when you ship on behalf of a reseller.
            company_name (str | Unset): Buyer's company name, stored with the delivery address and printed on the label and
                invoice.
            customer_gstin (str | Unset): Buyer's GSTIN, stored on the shipment and printed on the invoice.
            invoice_date (datetime.date | Unset): Date of your invoice, `YYYY-MM-DD`. For domestic orders it is only
                recorded in the order metadata (the shipment invoice date is the creation time). For international orders it
                becomes the shipment invoice date.
            ewaybill_no (str | Unset): E-way bill number when applicable.
            billing_isd_code (str | Unset): ISD (country calling) code of the billing phone, for example `91`. Defaults to
                the billing country's code.
            isd_code (str | Unset): ISD (country calling) code of the shipping phone, for example `91`. Stored with the
                order only when `is_order_revamp` is 1. Otherwise it is used only as the shipment ISD code when
                `billing_isd_code` is not sent.
            custom_order_id (str | Unset): Your own secondary order reference; stored with the order and added as an order
                tag.
            app_order_id (str | Unset): Order id in your application; stored with the order as the API order id.
            package_instructions (str | Unset): Free-text packing instructions stored with the order.
            channel_invoice_url (str | Unset): URL of the invoice you generated for this order.
            package_count (int | Unset): Number of packages, stored with the order (defaults to 1); not validated on this
                operation.
            is_order_revamp (int | Unset): Revamp flag, stored with the order. This operation does not change its validation
                set based on it. When 1 and `shipping_is_billing` is 1, the stored billing name/address/email/ISD are copied
                from the shipping_* fields instead of the billing_* fields. The validation set on this operation is unchanged.
            billing_alternate_phone (str | Unset): Alternate billing phone, stored with the order with spaces removed; not
                validated on this operation.
            invoice_url (str | Unset): Invoice URL, stored with the order; not validated on this operation.
            latitude (float | Unset): Delivery latitude, stored with the order when latitude and longitude are both sent;
                not validated on this operation.
            longitude (float | Unset): Delivery longitude, stored with the order when latitude and longitude are both sent;
                not validated on this operation.
     """

    order_id: str
    order_date: str
    channel_id: int
    billing_customer_name: str
    billing_last_name: str
    billing_address: str
    billing_city: str
    billing_pincode: str
    billing_state: str
    billing_country: str
    billing_email: str
    billing_phone: str
    shipping_is_billing: bool
    order_items: list[ChannelOrderItem]
    payment_method: str
    sub_total: float
    length: float
    breadth: float
    height: float
    weight: float
    pickup_location: str | Unset = UNSET
    comment: str | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    shipping_customer_name: str | Unset = UNSET
    shipping_last_name: str | Unset = UNSET
    shipping_address: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_city: str | Unset = UNSET
    shipping_pincode: str | Unset = UNSET
    shipping_country: str | Unset = UNSET
    shipping_state: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    shipping_phone: str | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    total_discount: float | Unset = UNSET
    billing_country_iso: str | Unset = UNSET
    shipping_country_iso: str | Unset = UNSET
    seller_cod_charge: float | Unset = UNSET
    shipping_mode: str | Unset = UNSET
    pickup_location_id: int | Unset = UNSET
    order_type: str | Unset = UNSET
    invoice_number: str | Unset = UNSET
    order_tag: str | Unset = UNSET
    is_insurance_opt: bool | Unset = UNSET
    is_document: bool | Unset = UNSET
    cod_charges: float | Unset = UNSET
    reseller_name: str | Unset = UNSET
    company_name: str | Unset = UNSET
    customer_gstin: str | Unset = UNSET
    invoice_date: datetime.date | Unset = UNSET
    ewaybill_no: str | Unset = UNSET
    billing_isd_code: str | Unset = UNSET
    isd_code: str | Unset = UNSET
    custom_order_id: str | Unset = UNSET
    app_order_id: str | Unset = UNSET
    package_instructions: str | Unset = UNSET
    channel_invoice_url: str | Unset = UNSET
    package_count: int | Unset = UNSET
    is_order_revamp: int | Unset = UNSET
    billing_alternate_phone: str | Unset = UNSET
    invoice_url: str | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_order_item import ChannelOrderItem # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date

        channel_id = self.channel_id

        billing_customer_name = self.billing_customer_name

        billing_last_name = self.billing_last_name

        billing_address = self.billing_address

        billing_city = self.billing_city

        billing_pincode = self.billing_pincode

        billing_state = self.billing_state

        billing_country = self.billing_country

        billing_email = self.billing_email

        billing_phone = self.billing_phone

        shipping_is_billing = self.shipping_is_billing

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

        pickup_location = self.pickup_location

        comment = self.comment

        billing_address_2 = self.billing_address_2

        shipping_customer_name = self.shipping_customer_name

        shipping_last_name = self.shipping_last_name

        shipping_address = self.shipping_address

        shipping_address_2 = self.shipping_address_2

        shipping_city = self.shipping_city

        shipping_pincode = self.shipping_pincode

        shipping_country = self.shipping_country

        shipping_state = self.shipping_state

        shipping_email = self.shipping_email

        shipping_phone = self.shipping_phone

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        transaction_charges = self.transaction_charges

        total_discount = self.total_discount

        billing_country_iso = self.billing_country_iso

        shipping_country_iso = self.shipping_country_iso

        seller_cod_charge = self.seller_cod_charge

        shipping_mode = self.shipping_mode

        pickup_location_id = self.pickup_location_id

        order_type = self.order_type

        invoice_number = self.invoice_number

        order_tag = self.order_tag

        is_insurance_opt = self.is_insurance_opt

        is_document = self.is_document

        cod_charges = self.cod_charges

        reseller_name = self.reseller_name

        company_name = self.company_name

        customer_gstin = self.customer_gstin

        invoice_date: str | Unset = UNSET
        if not isinstance(self.invoice_date, Unset):
            invoice_date = self.invoice_date.isoformat()

        ewaybill_no = self.ewaybill_no

        billing_isd_code = self.billing_isd_code

        isd_code = self.isd_code

        custom_order_id = self.custom_order_id

        app_order_id = self.app_order_id

        package_instructions = self.package_instructions

        channel_invoice_url = self.channel_invoice_url

        package_count = self.package_count

        is_order_revamp = self.is_order_revamp

        billing_alternate_phone = self.billing_alternate_phone

        invoice_url = self.invoice_url

        latitude = self.latitude

        longitude = self.longitude


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_date": order_date,
            "channel_id": channel_id,
            "billing_customer_name": billing_customer_name,
            "billing_last_name": billing_last_name,
            "billing_address": billing_address,
            "billing_city": billing_city,
            "billing_pincode": billing_pincode,
            "billing_state": billing_state,
            "billing_country": billing_country,
            "billing_email": billing_email,
            "billing_phone": billing_phone,
            "shipping_is_billing": shipping_is_billing,
            "order_items": order_items,
            "payment_method": payment_method,
            "sub_total": sub_total,
            "length": length,
            "breadth": breadth,
            "height": height,
            "weight": weight,
        })
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if comment is not UNSET:
            field_dict["comment"] = comment
        if billing_address_2 is not UNSET:
            field_dict["billing_address_2"] = billing_address_2
        if shipping_customer_name is not UNSET:
            field_dict["shipping_customer_name"] = shipping_customer_name
        if shipping_last_name is not UNSET:
            field_dict["shipping_last_name"] = shipping_last_name
        if shipping_address is not UNSET:
            field_dict["shipping_address"] = shipping_address
        if shipping_address_2 is not UNSET:
            field_dict["shipping_address_2"] = shipping_address_2
        if shipping_city is not UNSET:
            field_dict["shipping_city"] = shipping_city
        if shipping_pincode is not UNSET:
            field_dict["shipping_pincode"] = shipping_pincode
        if shipping_country is not UNSET:
            field_dict["shipping_country"] = shipping_country
        if shipping_state is not UNSET:
            field_dict["shipping_state"] = shipping_state
        if shipping_email is not UNSET:
            field_dict["shipping_email"] = shipping_email
        if shipping_phone is not UNSET:
            field_dict["shipping_phone"] = shipping_phone
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if transaction_charges is not UNSET:
            field_dict["transaction_charges"] = transaction_charges
        if total_discount is not UNSET:
            field_dict["total_discount"] = total_discount
        if billing_country_iso is not UNSET:
            field_dict["billing_country_iso"] = billing_country_iso
        if shipping_country_iso is not UNSET:
            field_dict["shipping_country_iso"] = shipping_country_iso
        if seller_cod_charge is not UNSET:
            field_dict["seller_cod_charge"] = seller_cod_charge
        if shipping_mode is not UNSET:
            field_dict["shipping_mode"] = shipping_mode
        if pickup_location_id is not UNSET:
            field_dict["pickup_location_id"] = pickup_location_id
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if invoice_number is not UNSET:
            field_dict["invoice_number"] = invoice_number
        if order_tag is not UNSET:
            field_dict["order_tag"] = order_tag
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if is_document is not UNSET:
            field_dict["is_document"] = is_document
        if cod_charges is not UNSET:
            field_dict["cod_charges"] = cod_charges
        if reseller_name is not UNSET:
            field_dict["reseller_name"] = reseller_name
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if customer_gstin is not UNSET:
            field_dict["customer_gstin"] = customer_gstin
        if invoice_date is not UNSET:
            field_dict["invoice_date"] = invoice_date
        if ewaybill_no is not UNSET:
            field_dict["ewaybill_no"] = ewaybill_no
        if billing_isd_code is not UNSET:
            field_dict["billing_isd_code"] = billing_isd_code
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if custom_order_id is not UNSET:
            field_dict["custom_order_id"] = custom_order_id
        if app_order_id is not UNSET:
            field_dict["app_order_id"] = app_order_id
        if package_instructions is not UNSET:
            field_dict["package_instructions"] = package_instructions
        if channel_invoice_url is not UNSET:
            field_dict["channel_invoice_url"] = channel_invoice_url
        if package_count is not UNSET:
            field_dict["package_count"] = package_count
        if is_order_revamp is not UNSET:
            field_dict["is_order_revamp"] = is_order_revamp
        if billing_alternate_phone is not UNSET:
            field_dict["billing_alternate_phone"] = billing_alternate_phone
        if invoice_url is not UNSET:
            field_dict["invoice_url"] = invoice_url
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_order_item import ChannelOrderItem # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = d.pop("order_date")

        channel_id = d.pop("channel_id")

        billing_customer_name = d.pop("billing_customer_name")

        billing_last_name = d.pop("billing_last_name")

        billing_address = d.pop("billing_address")

        billing_city = d.pop("billing_city")

        billing_pincode = d.pop("billing_pincode")

        billing_state = d.pop("billing_state")

        billing_country = d.pop("billing_country")

        billing_email = d.pop("billing_email")

        billing_phone = d.pop("billing_phone")

        shipping_is_billing = d.pop("shipping_is_billing")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = ChannelOrderItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        payment_method = d.pop("payment_method")

        sub_total = d.pop("sub_total")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        weight = d.pop("weight")

        pickup_location = d.pop("pickup_location", UNSET)

        comment = d.pop("comment", UNSET)

        billing_address_2 = d.pop("billing_address_2", UNSET)

        shipping_customer_name = d.pop("shipping_customer_name", UNSET)

        shipping_last_name = d.pop("shipping_last_name", UNSET)

        shipping_address = d.pop("shipping_address", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_city = d.pop("shipping_city", UNSET)

        shipping_pincode = d.pop("shipping_pincode", UNSET)

        shipping_country = d.pop("shipping_country", UNSET)

        shipping_state = d.pop("shipping_state", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        shipping_phone = d.pop("shipping_phone", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        billing_country_iso = d.pop("billing_country_iso", UNSET)

        shipping_country_iso = d.pop("shipping_country_iso", UNSET)

        seller_cod_charge = d.pop("seller_cod_charge", UNSET)

        shipping_mode = d.pop("shipping_mode", UNSET)

        pickup_location_id = d.pop("pickup_location_id", UNSET)

        order_type = d.pop("order_type", UNSET)

        invoice_number = d.pop("invoice_number", UNSET)

        order_tag = d.pop("order_tag", UNSET)

        is_insurance_opt = d.pop("is_insurance_opt", UNSET)

        is_document = d.pop("is_document", UNSET)

        cod_charges = d.pop("cod_charges", UNSET)

        reseller_name = d.pop("reseller_name", UNSET)

        company_name = d.pop("company_name", UNSET)

        customer_gstin = d.pop("customer_gstin", UNSET)

        _invoice_date = d.pop("invoice_date", UNSET)
        invoice_date: datetime.date | Unset
        if isinstance(_invoice_date,  Unset):
            invoice_date = UNSET
        else:
            invoice_date = datetime.date.fromisoformat(_invoice_date)




        ewaybill_no = d.pop("ewaybill_no", UNSET)

        billing_isd_code = d.pop("billing_isd_code", UNSET)

        isd_code = d.pop("isd_code", UNSET)

        custom_order_id = d.pop("custom_order_id", UNSET)

        app_order_id = d.pop("app_order_id", UNSET)

        package_instructions = d.pop("package_instructions", UNSET)

        channel_invoice_url = d.pop("channel_invoice_url", UNSET)

        package_count = d.pop("package_count", UNSET)

        is_order_revamp = d.pop("is_order_revamp", UNSET)

        billing_alternate_phone = d.pop("billing_alternate_phone", UNSET)

        invoice_url = d.pop("invoice_url", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        create_channel_order_body = cls(
            order_id=order_id,
            order_date=order_date,
            channel_id=channel_id,
            billing_customer_name=billing_customer_name,
            billing_last_name=billing_last_name,
            billing_address=billing_address,
            billing_city=billing_city,
            billing_pincode=billing_pincode,
            billing_state=billing_state,
            billing_country=billing_country,
            billing_email=billing_email,
            billing_phone=billing_phone,
            shipping_is_billing=shipping_is_billing,
            order_items=order_items,
            payment_method=payment_method,
            sub_total=sub_total,
            length=length,
            breadth=breadth,
            height=height,
            weight=weight,
            pickup_location=pickup_location,
            comment=comment,
            billing_address_2=billing_address_2,
            shipping_customer_name=shipping_customer_name,
            shipping_last_name=shipping_last_name,
            shipping_address=shipping_address,
            shipping_address_2=shipping_address_2,
            shipping_city=shipping_city,
            shipping_pincode=shipping_pincode,
            shipping_country=shipping_country,
            shipping_state=shipping_state,
            shipping_email=shipping_email,
            shipping_phone=shipping_phone,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            transaction_charges=transaction_charges,
            total_discount=total_discount,
            billing_country_iso=billing_country_iso,
            shipping_country_iso=shipping_country_iso,
            seller_cod_charge=seller_cod_charge,
            shipping_mode=shipping_mode,
            pickup_location_id=pickup_location_id,
            order_type=order_type,
            invoice_number=invoice_number,
            order_tag=order_tag,
            is_insurance_opt=is_insurance_opt,
            is_document=is_document,
            cod_charges=cod_charges,
            reseller_name=reseller_name,
            company_name=company_name,
            customer_gstin=customer_gstin,
            invoice_date=invoice_date,
            ewaybill_no=ewaybill_no,
            billing_isd_code=billing_isd_code,
            isd_code=isd_code,
            custom_order_id=custom_order_id,
            app_order_id=app_order_id,
            package_instructions=package_instructions,
            channel_invoice_url=channel_invoice_url,
            package_count=package_count,
            is_order_revamp=is_order_revamp,
            billing_alternate_phone=billing_alternate_phone,
            invoice_url=invoice_url,
            latitude=latitude,
            longitude=longitude,
        )


        create_channel_order_body.additional_properties = d
        return create_channel_order_body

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
