from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_international_shipment_body_shipping_service_type import check_create_international_shipment_body_shipping_service_type
from ..models.create_international_shipment_body_shipping_service_type import CreateInternationalShipmentBodyShippingServiceType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.create_international_shipment_body_order_items_item import CreateInternationalShipmentBodyOrderItemsItem
  from ..models.create_international_shipment_body_vendor_details import CreateInternationalShipmentBodyVendorDetails





T = TypeVar("T", bound="CreateInternationalShipmentBody")



@_attrs_define
class CreateInternationalShipmentBody:
    """ 
        Attributes:
            order_id (str): Your own order id. Must be unique for the channel on your account; if an order with this id
                already exists on your account, that order is reused instead of creating a new one (so a retry is safe).
            order_date (datetime.datetime): Order placement date. Required; a date within the last 6 months.
            billing_customer_name (str): Billing contact first name. Required.
            billing_last_name (str): Billing contact last name. The key must be present in the payload; the value may be
                empty.
            billing_address (str): Billing address line 1. Required; 3 to 190 characters.
            billing_city (str): Billing city. Required; at most 30 characters.
            billing_pincode (str): Billing postcode. Always required: when billing_country is exactly 'India' it must be a
                6-digit number of at least 100000; for every other value (including 'india' in lower case) it is at most 20
                characters, whether or not the destination country uses postcodes.
            billing_state (str): Billing state (required).
            billing_country (str): Billing country name. Required. When it is 'india' (any case) billing_phone must be 10
                digits and the e-way bill fields are checked; the billing_pincode rule additionally looks for exactly 'India'.
            billing_phone (str): Billing phone. Required and numeric; exactly 10 digits when billing_country is 'india' (any
                case), any length otherwise.
            shipping_is_billing (bool): Required; true or false. When true the billing address is reused for shipping; when
                0 the shipping_* fields become required.
            order_items (list[CreateInternationalShipmentBodyOrderItemsItem]): Line items in the shipment; required. The
                value is not checked to be an array.
            payment_method (str): Payment method for the order (e.g. Prepaid / COD); the response cod flag is derived from
                the persisted order payment_method.
            sub_total (float): Order sub-total before shipping, gift-wrap and transaction charges. Required, numeric.
                Rounded to 2 decimal places when stored.
            length (float): Package length in cm. Required, at least 0.5; becomes optional (any positive number) only when
                skip_dimensions is sent and true. 0 is accepted as positive.
            breadth (float): Package breadth in cm. Required, at least 0.5, unless skip_dimensions is sent and true.
            height (float): Package height in cm. Required, at least 0.5, unless skip_dimensions is sent and true.
            weight (float): Package weight in kg. Required, at least 0.005; becomes optional (still at least 0.005 when
                sent) only when skip_weight is sent and true.
            currency (str): Currency of the declared order values. Required.
            channel_id (int | Unset): Id of an existing channel on your account. It scopes the order_id uniqueness check.
            billing_email (str | Unset): Billing contact email. Optional; validated as email when supplied.
            shipping_customer_name (str | Unset): Shipping contact first name. Required when shipping_is_billing is 0.
            shipping_last_name (str | Unset): Shipping contact last name (string, optional).
            shipping_address (str | Unset): Shipping address line 1. Required when shipping_is_billing is 0; 3 to 190
                characters.
            shipping_address_2 (str | Unset): Shipping address line 2.
            shipping_city (str | Unset): Shipping city. Required when shipping_is_billing is 0; at most 30 characters.
            order_type (int | Unset):
            shipping_country (str | Unset): Destination country. Required when shipping_is_billing is 0.
            shipping_pincode (str | Unset): Destination postcode. Only checked when shipping_is_billing is 0: for
                shipping_country 'India' it is required, a 6-digit number of at least 100000; for other countries it is required
                (at most 20 characters) only when that country uses postcodes, and not checked otherwise.
            shipping_state (str | Unset): Shipping state. Required when shipping_is_billing is 0.
            shipping_email (str | Unset): Shipping contact email (optional, validated as email when supplied).
            product_category (str | Unset):
            shipping_phone (str | Unset): Destination phone. Always checked: an empty value answers 400 'Customer phone is
                empty'. When shipping_is_billing is 0 it must be numeric — exactly 10 digits for India, any length otherwise.
            pickup_location (str | Unset): Pickup location nickname. Required whenever vendor_details is sent, and
                vendor_details.pickup_location must equal this value.
            vendor_details (CreateInternationalShipmentBodyVendorDetails | Unset): Pickup vendor / seller address block. May
                be omitted, but must not be empty when present. When present, pickup_location is required and every listed sub-
                field becomes required. Only used when the pickup location does not already exist on your account.
            purpose_of_shipment (float | Unset): Shipment purpose; optional, numeric: 0 GIFT, 1 SAMPLE, 2 COMMERCIAL, 3
                CARGO, 4 HAZARDOUS, 5 REEFER, 6 ODC, 7 GENERAL. Value 2 makes order_items[].hsn mandatory. Defaulted from your
                international order preferences when the key is absent.
            igst_payment_status (str | Unset): IGST payment status for the export invoice; optional. Defaulted from your
                international order preferences when empty.
            terms_of_invoice (str | Unset): Invoice incoterm; optional.
            igst_amount (int | Unset):
            ioss (str | Unset):
            pickup_location_id (int | Unset):
            billing_address_2 (str | Unset): Billing address line 2.
            shipping_charges (float | Unset): Shipping charges collected from the buyer; optional, numeric. Rounded to 2
                decimal places when stored.
            giftwrap_charges (float | Unset): Gift-wrap charges; optional, numeric. Rounded to 2 decimal places when stored.
            total_discount (float | Unset): Order-level discount; optional, numeric. Rounded to 2 decimal places when
                stored.
            transaction_charges (float | Unset): Transaction charges; optional, numeric. Rounded to 2 decimal places when
                stored.
            courier_id (int | Unset): Preferred courier id (must be an existing courier). When set, serviceability selection
                is skipped and the courier is used directly; if it is not serviceable the payload carries awb_assign_error
                'Given courier_id is not serviceable!!'.
            service_type_id (str | Unset): Courier service/type identifier forwarded to AWB assignment, pickup and
                label/manifest generation; when non-empty it is sent instead of the serviceability-selected courier_id.
            service_type (str | Unset): Service type forwarded verbatim to the AWB-assignment payload (only on the
                shipment_id branch). Not validated here.
            shipping_service_type (CreateInternationalShipmentBodyShippingServiceType | Unset): Delivery service type.
                Checked against the listed values only when the key is sent.
            pickup_schedule_time (str | Unset): Pickup slot forwarded verbatim in the AWB-assignment / pickup / label /
                manifest payload. Not validated.
            pdf_format (str | Unset): Label PDF format forwarded to AWB assignment and label generation when the key is set.
                Not validated.
            is_insurance_opt (bool | Unset): Explicit insurance opt-in used when assigning the AWB. When omitted, the
                insurance choice saved when the order was created is used.
            commodity (bool | Unset): Commodity ('items under 3C') flag; optional, true or false. Defaulted from your
                international order preferences when empty.
            mies (bool | Unset): MEIS scheme flag; optional, true or false. Defaulted from your international order
                preferences when empty.
            lut_number (str | Unset): LUT number passed through to ad-hoc order creation; defaulted from your saved
                international order preferences when empty. Not validated here.
            abn_number (str | Unset): Australian Business Number passed through to order creation; defaulted from your saved
                international order preferences when empty.
            swiss_vat (str | Unset): Swiss VAT identifier passed through to order creation; defaulted from your saved
                international order preferences when empty.
            rfc_code (str | Unset): Mexican RFC code passed through to order creation; defaulted from your saved
                international order preferences when empty.
            rfc_type (str | Unset): Mexican RFC type passed through to order creation; defaulted from your saved
                international order preferences when empty.
            channel_invoice_no (str | Unset): Seller invoice number; optional. Must be unique among your invoice numbers,
                unless an order with this channel_order_id already exists on your account (a retry of the same order skips the
                uniqueness check).
            franchise_seller_id (int | Unset): Franchise seller id (nullable). A non-zero, non-null value must exist in
                franchise_sellers for the authenticated company, else 'Given franchise seller is invalid.'
            ewaybill_no (str | Unset): 12-digit numeric e-way bill number. Only checked when billing_country is 'india' (any
                case) and the value is non-empty; for other billing countries it is not validated.
            ewaybill_invoice (str | Unset): E-way bill invoice reference. Required together with ewaybill_no; only checked
                when the billing country is India and ewaybill_no is non-empty.
            ewaybill_url (str | Unset): E-way bill document URL. Required together with ewaybill_no; only checked when the
                billing country is India and ewaybill_no is non-empty.
            payment_transaction_id (str | Unset): Payment transaction reference. When either this or website_url is non-
                empty, both become required (this one 1 to 10 characters, website_url 5 to 50) — supply both or neither.
            website_url (str | Unset): Seller website URL. Must be supplied together with payment_transaction_id.
            request_pickup (bool | Unset): Whether the wrapper should schedule pickup after AWB assignment. Pickup runs when
                the key is absent, or present and truthy; a present falsy value skips it. Default: True.
            pickup_date (datetime.date | Unset): Requested pickup date forwarded to AWB assignment; defaults to today when
                empty. If the key is present and resolves to a date other than today, manifest generation is skipped ('Skipped
                Manifest generation due to Future Pickup Booking').
            print_label (bool | Unset): Present and falsy skips label generation ('Skipped Label printing').
            generate_manifest (bool | Unset): Present and falsy skips manifest generation ('Skipped Manifest generation').
     """

    order_id: str
    order_date: datetime.datetime
    billing_customer_name: str
    billing_last_name: str
    billing_address: str
    billing_city: str
    billing_pincode: str
    billing_state: str
    billing_country: str
    billing_phone: str
    shipping_is_billing: bool
    order_items: list[CreateInternationalShipmentBodyOrderItemsItem]
    payment_method: str
    sub_total: float
    length: float
    breadth: float
    height: float
    weight: float
    currency: str
    channel_id: int | Unset = UNSET
    billing_email: str | Unset = UNSET
    shipping_customer_name: str | Unset = UNSET
    shipping_last_name: str | Unset = UNSET
    shipping_address: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_city: str | Unset = UNSET
    order_type: int | Unset = UNSET
    shipping_country: str | Unset = UNSET
    shipping_pincode: str | Unset = UNSET
    shipping_state: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    product_category: str | Unset = UNSET
    shipping_phone: str | Unset = UNSET
    pickup_location: str | Unset = UNSET
    vendor_details: CreateInternationalShipmentBodyVendorDetails | Unset = UNSET
    purpose_of_shipment: float | Unset = UNSET
    igst_payment_status: str | Unset = UNSET
    terms_of_invoice: str | Unset = UNSET
    igst_amount: int | Unset = UNSET
    ioss: str | Unset = UNSET
    pickup_location_id: int | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    total_discount: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    courier_id: int | Unset = UNSET
    service_type_id: str | Unset = UNSET
    service_type: str | Unset = UNSET
    shipping_service_type: CreateInternationalShipmentBodyShippingServiceType | Unset = UNSET
    pickup_schedule_time: str | Unset = UNSET
    pdf_format: str | Unset = UNSET
    is_insurance_opt: bool | Unset = UNSET
    commodity: bool | Unset = UNSET
    mies: bool | Unset = UNSET
    lut_number: str | Unset = UNSET
    abn_number: str | Unset = UNSET
    swiss_vat: str | Unset = UNSET
    rfc_code: str | Unset = UNSET
    rfc_type: str | Unset = UNSET
    channel_invoice_no: str | Unset = UNSET
    franchise_seller_id: int | Unset = UNSET
    ewaybill_no: str | Unset = UNSET
    ewaybill_invoice: str | Unset = UNSET
    ewaybill_url: str | Unset = UNSET
    payment_transaction_id: str | Unset = UNSET
    website_url: str | Unset = UNSET
    request_pickup: bool | Unset = True
    pickup_date: datetime.date | Unset = UNSET
    print_label: bool | Unset = UNSET
    generate_manifest: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_international_shipment_body_order_items_item import CreateInternationalShipmentBodyOrderItemsItem # noqa: PLC0415
        from ..models.create_international_shipment_body_vendor_details import CreateInternationalShipmentBodyVendorDetails # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date.isoformat()

        billing_customer_name = self.billing_customer_name

        billing_last_name = self.billing_last_name

        billing_address = self.billing_address

        billing_city = self.billing_city

        billing_pincode = self.billing_pincode

        billing_state = self.billing_state

        billing_country = self.billing_country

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

        currency = self.currency

        channel_id = self.channel_id

        billing_email = self.billing_email

        shipping_customer_name = self.shipping_customer_name

        shipping_last_name = self.shipping_last_name

        shipping_address = self.shipping_address

        shipping_address_2 = self.shipping_address_2

        shipping_city = self.shipping_city

        order_type = self.order_type

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_state = self.shipping_state

        shipping_email = self.shipping_email

        product_category = self.product_category

        shipping_phone = self.shipping_phone

        pickup_location = self.pickup_location

        vendor_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vendor_details, Unset):
            vendor_details = self.vendor_details.to_dict()

        purpose_of_shipment = self.purpose_of_shipment

        igst_payment_status = self.igst_payment_status

        terms_of_invoice = self.terms_of_invoice

        igst_amount = self.igst_amount

        ioss = self.ioss

        pickup_location_id = self.pickup_location_id

        billing_address_2 = self.billing_address_2

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        total_discount = self.total_discount

        transaction_charges = self.transaction_charges

        courier_id = self.courier_id

        service_type_id = self.service_type_id

        service_type = self.service_type

        shipping_service_type: str | Unset = UNSET
        if not isinstance(self.shipping_service_type, Unset):
            shipping_service_type = self.shipping_service_type


        pickup_schedule_time = self.pickup_schedule_time

        pdf_format = self.pdf_format

        is_insurance_opt = self.is_insurance_opt

        commodity = self.commodity

        mies = self.mies

        lut_number = self.lut_number

        abn_number = self.abn_number

        swiss_vat = self.swiss_vat

        rfc_code = self.rfc_code

        rfc_type = self.rfc_type

        channel_invoice_no = self.channel_invoice_no

        franchise_seller_id = self.franchise_seller_id

        ewaybill_no = self.ewaybill_no

        ewaybill_invoice = self.ewaybill_invoice

        ewaybill_url = self.ewaybill_url

        payment_transaction_id = self.payment_transaction_id

        website_url = self.website_url

        request_pickup = self.request_pickup

        pickup_date: str | Unset = UNSET
        if not isinstance(self.pickup_date, Unset):
            pickup_date = self.pickup_date.isoformat()

        print_label = self.print_label

        generate_manifest = self.generate_manifest


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_date": order_date,
            "billing_customer_name": billing_customer_name,
            "billing_last_name": billing_last_name,
            "billing_address": billing_address,
            "billing_city": billing_city,
            "billing_pincode": billing_pincode,
            "billing_state": billing_state,
            "billing_country": billing_country,
            "billing_phone": billing_phone,
            "shipping_is_billing": shipping_is_billing,
            "order_items": order_items,
            "payment_method": payment_method,
            "sub_total": sub_total,
            "length": length,
            "breadth": breadth,
            "height": height,
            "weight": weight,
            "currency": currency,
        })
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if billing_email is not UNSET:
            field_dict["billing_email"] = billing_email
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
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if shipping_country is not UNSET:
            field_dict["shipping_country"] = shipping_country
        if shipping_pincode is not UNSET:
            field_dict["shipping_pincode"] = shipping_pincode
        if shipping_state is not UNSET:
            field_dict["shipping_state"] = shipping_state
        if shipping_email is not UNSET:
            field_dict["shipping_email"] = shipping_email
        if product_category is not UNSET:
            field_dict["product_category"] = product_category
        if shipping_phone is not UNSET:
            field_dict["shipping_phone"] = shipping_phone
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if vendor_details is not UNSET:
            field_dict["vendor_details"] = vendor_details
        if purpose_of_shipment is not UNSET:
            field_dict["purpose_of_shipment"] = purpose_of_shipment
        if igst_payment_status is not UNSET:
            field_dict["igstPaymentStatus"] = igst_payment_status
        if terms_of_invoice is not UNSET:
            field_dict["Terms_Of_Invoice"] = terms_of_invoice
        if igst_amount is not UNSET:
            field_dict["igst_amount"] = igst_amount
        if ioss is not UNSET:
            field_dict["ioss"] = ioss
        if pickup_location_id is not UNSET:
            field_dict["pickup_location_id"] = pickup_location_id
        if billing_address_2 is not UNSET:
            field_dict["billing_address_2"] = billing_address_2
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if total_discount is not UNSET:
            field_dict["total_discount"] = total_discount
        if transaction_charges is not UNSET:
            field_dict["transaction_charges"] = transaction_charges
        if courier_id is not UNSET:
            field_dict["courier_id"] = courier_id
        if service_type_id is not UNSET:
            field_dict["service_type_id"] = service_type_id
        if service_type is not UNSET:
            field_dict["service_type"] = service_type
        if shipping_service_type is not UNSET:
            field_dict["shipping_service_type"] = shipping_service_type
        if pickup_schedule_time is not UNSET:
            field_dict["pickup_schedule_time"] = pickup_schedule_time
        if pdf_format is not UNSET:
            field_dict["pdf_format"] = pdf_format
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if commodity is not UNSET:
            field_dict["commodity"] = commodity
        if mies is not UNSET:
            field_dict["mies"] = mies
        if lut_number is not UNSET:
            field_dict["lut_number"] = lut_number
        if abn_number is not UNSET:
            field_dict["abn_number"] = abn_number
        if swiss_vat is not UNSET:
            field_dict["swiss_vat"] = swiss_vat
        if rfc_code is not UNSET:
            field_dict["rfc_code"] = rfc_code
        if rfc_type is not UNSET:
            field_dict["rfc_type"] = rfc_type
        if channel_invoice_no is not UNSET:
            field_dict["channel_invoice_no"] = channel_invoice_no
        if franchise_seller_id is not UNSET:
            field_dict["franchise_seller_id"] = franchise_seller_id
        if ewaybill_no is not UNSET:
            field_dict["ewaybill_no"] = ewaybill_no
        if ewaybill_invoice is not UNSET:
            field_dict["ewaybill_invoice"] = ewaybill_invoice
        if ewaybill_url is not UNSET:
            field_dict["ewaybill_url"] = ewaybill_url
        if payment_transaction_id is not UNSET:
            field_dict["payment_transaction_id"] = payment_transaction_id
        if website_url is not UNSET:
            field_dict["website_url"] = website_url
        if request_pickup is not UNSET:
            field_dict["request_pickup"] = request_pickup
        if pickup_date is not UNSET:
            field_dict["pickup_date"] = pickup_date
        if print_label is not UNSET:
            field_dict["print_label"] = print_label
        if generate_manifest is not UNSET:
            field_dict["generate_manifest"] = generate_manifest

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_international_shipment_body_order_items_item import CreateInternationalShipmentBodyOrderItemsItem # noqa: PLC0415
        from ..models.create_international_shipment_body_vendor_details import CreateInternationalShipmentBodyVendorDetails # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = datetime.datetime.fromisoformat(d.pop("order_date"))




        billing_customer_name = d.pop("billing_customer_name")

        billing_last_name = d.pop("billing_last_name")

        billing_address = d.pop("billing_address")

        billing_city = d.pop("billing_city")

        billing_pincode = d.pop("billing_pincode")

        billing_state = d.pop("billing_state")

        billing_country = d.pop("billing_country")

        billing_phone = d.pop("billing_phone")

        shipping_is_billing = d.pop("shipping_is_billing")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = CreateInternationalShipmentBodyOrderItemsItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        payment_method = d.pop("payment_method")

        sub_total = d.pop("sub_total")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        weight = d.pop("weight")

        currency = d.pop("currency")

        channel_id = d.pop("channel_id", UNSET)

        billing_email = d.pop("billing_email", UNSET)

        shipping_customer_name = d.pop("shipping_customer_name", UNSET)

        shipping_last_name = d.pop("shipping_last_name", UNSET)

        shipping_address = d.pop("shipping_address", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_city = d.pop("shipping_city", UNSET)

        order_type = d.pop("order_type", UNSET)

        shipping_country = d.pop("shipping_country", UNSET)

        shipping_pincode = d.pop("shipping_pincode", UNSET)

        shipping_state = d.pop("shipping_state", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        product_category = d.pop("product_category", UNSET)

        shipping_phone = d.pop("shipping_phone", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        _vendor_details = d.pop("vendor_details", UNSET)
        vendor_details: CreateInternationalShipmentBodyVendorDetails | Unset
        if isinstance(_vendor_details,  Unset):
            vendor_details = UNSET
        else:
            vendor_details = CreateInternationalShipmentBodyVendorDetails.from_dict(_vendor_details)




        purpose_of_shipment = d.pop("purpose_of_shipment", UNSET)

        igst_payment_status = d.pop("igstPaymentStatus", UNSET)

        terms_of_invoice = d.pop("Terms_Of_Invoice", UNSET)

        igst_amount = d.pop("igst_amount", UNSET)

        ioss = d.pop("ioss", UNSET)

        pickup_location_id = d.pop("pickup_location_id", UNSET)

        billing_address_2 = d.pop("billing_address_2", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        courier_id = d.pop("courier_id", UNSET)

        service_type_id = d.pop("service_type_id", UNSET)

        service_type = d.pop("service_type", UNSET)

        _shipping_service_type = d.pop("shipping_service_type", UNSET)
        shipping_service_type: CreateInternationalShipmentBodyShippingServiceType | Unset
        if isinstance(_shipping_service_type,  Unset):
            shipping_service_type = UNSET
        else:
            shipping_service_type = check_create_international_shipment_body_shipping_service_type(_shipping_service_type)




        pickup_schedule_time = d.pop("pickup_schedule_time", UNSET)

        pdf_format = d.pop("pdf_format", UNSET)

        is_insurance_opt = d.pop("is_insurance_opt", UNSET)

        commodity = d.pop("commodity", UNSET)

        mies = d.pop("mies", UNSET)

        lut_number = d.pop("lut_number", UNSET)

        abn_number = d.pop("abn_number", UNSET)

        swiss_vat = d.pop("swiss_vat", UNSET)

        rfc_code = d.pop("rfc_code", UNSET)

        rfc_type = d.pop("rfc_type", UNSET)

        channel_invoice_no = d.pop("channel_invoice_no", UNSET)

        franchise_seller_id = d.pop("franchise_seller_id", UNSET)

        ewaybill_no = d.pop("ewaybill_no", UNSET)

        ewaybill_invoice = d.pop("ewaybill_invoice", UNSET)

        ewaybill_url = d.pop("ewaybill_url", UNSET)

        payment_transaction_id = d.pop("payment_transaction_id", UNSET)

        website_url = d.pop("website_url", UNSET)

        request_pickup = d.pop("request_pickup", UNSET)

        _pickup_date = d.pop("pickup_date", UNSET)
        pickup_date: datetime.date | Unset
        if isinstance(_pickup_date,  Unset):
            pickup_date = UNSET
        else:
            pickup_date = datetime.date.fromisoformat(_pickup_date)




        print_label = d.pop("print_label", UNSET)

        generate_manifest = d.pop("generate_manifest", UNSET)

        create_international_shipment_body = cls(
            order_id=order_id,
            order_date=order_date,
            billing_customer_name=billing_customer_name,
            billing_last_name=billing_last_name,
            billing_address=billing_address,
            billing_city=billing_city,
            billing_pincode=billing_pincode,
            billing_state=billing_state,
            billing_country=billing_country,
            billing_phone=billing_phone,
            shipping_is_billing=shipping_is_billing,
            order_items=order_items,
            payment_method=payment_method,
            sub_total=sub_total,
            length=length,
            breadth=breadth,
            height=height,
            weight=weight,
            currency=currency,
            channel_id=channel_id,
            billing_email=billing_email,
            shipping_customer_name=shipping_customer_name,
            shipping_last_name=shipping_last_name,
            shipping_address=shipping_address,
            shipping_address_2=shipping_address_2,
            shipping_city=shipping_city,
            order_type=order_type,
            shipping_country=shipping_country,
            shipping_pincode=shipping_pincode,
            shipping_state=shipping_state,
            shipping_email=shipping_email,
            product_category=product_category,
            shipping_phone=shipping_phone,
            pickup_location=pickup_location,
            vendor_details=vendor_details,
            purpose_of_shipment=purpose_of_shipment,
            igst_payment_status=igst_payment_status,
            terms_of_invoice=terms_of_invoice,
            igst_amount=igst_amount,
            ioss=ioss,
            pickup_location_id=pickup_location_id,
            billing_address_2=billing_address_2,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            total_discount=total_discount,
            transaction_charges=transaction_charges,
            courier_id=courier_id,
            service_type_id=service_type_id,
            service_type=service_type,
            shipping_service_type=shipping_service_type,
            pickup_schedule_time=pickup_schedule_time,
            pdf_format=pdf_format,
            is_insurance_opt=is_insurance_opt,
            commodity=commodity,
            mies=mies,
            lut_number=lut_number,
            abn_number=abn_number,
            swiss_vat=swiss_vat,
            rfc_code=rfc_code,
            rfc_type=rfc_type,
            channel_invoice_no=channel_invoice_no,
            franchise_seller_id=franchise_seller_id,
            ewaybill_no=ewaybill_no,
            ewaybill_invoice=ewaybill_invoice,
            ewaybill_url=ewaybill_url,
            payment_transaction_id=payment_transaction_id,
            website_url=website_url,
            request_pickup=request_pickup,
            pickup_date=pickup_date,
            print_label=print_label,
            generate_manifest=generate_manifest,
        )


        create_international_shipment_body.additional_properties = d
        return create_international_shipment_body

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
