from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_international_order_body_purpose_of_shipment import check_create_international_order_body_purpose_of_shipment
from ..models.create_international_order_body_purpose_of_shipment import CreateInternationalOrderBodyPurposeOfShipment
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.create_international_order_body_document_details import CreateInternationalOrderBodyDocumentDetails
  from ..models.create_international_order_body_franchisee_seller import CreateInternationalOrderBodyFranchiseeSeller
  from ..models.create_international_order_body_pickup_address import CreateInternationalOrderBodyPickupAddress
  from ..models.international_order_item import InternationalOrderItem





T = TypeVar("T", bound="CreateInternationalOrderBody")



@_attrs_define
class CreateInternationalOrderBody:
    """ 
        Attributes:
            order_id (str): The order id you want to specify to the order. Max char: 50. It cannot start with ?, ! or = and
                cannot contain + \\ , * ^ %. If the id already exists on the same channel, the existing order is returned
                instead of a new one being created.
            order_date (datetime.datetime): The date of order creation in yyyy-mm-dd format. Time is additional. The date
                cannot be more than 6 months before today.
            billing_customer_name (str): First name of the billed customer. Required.
            billing_last_name (str): Last name of the billed customer. Required key; the value may be empty.
            billing_address (str): Address details of the billed customer. Required; 1 to 190 characters.
            billing_city (str): Billing address city. Max char: 30.
            billing_state (str): Billing address state. Required.
            billing_country (str): Billing address country. Required. It decides whether the Indian (6-digit pincode,
                10-digit phone) or the international billing rules apply.
            billing_pincode (str): Pincode of the billing address. Required: a 6-digit number (100000 or more) when the
                billing country is India; otherwise up to 20 characters.
            shipping_is_billing (bool): Whether the shipping address is the same as billing address. 1 or 'true' for yes and
                0 or 'false' for no. Required. When it is 0/false the shipping phone becomes required and, for an Indian
                delivery address, the other shipping fields as well.
            order_items (list[InternationalOrderItem]): List of items and their relevant fields in the form of Array.
                Required. The same SKU cannot appear twice (unless it is a document order).
            payment_method (str): The method of payment. For international orders only Prepaid is accepted; COD is rejected.
            sub_total (float): Calculated sub total amount in Rupee after deductions. Required; numeric.
            weight (float): The weight of the package in kgs. Required; more than 0 and at most 10000 for international
                orders (1000 for Indian destinations).
            length (float): The length of the package in cms. Required; must be at least 0.5.
            breadth (float): The breadth of the package in cms. Required; must be at least 0.5.
            height (float): The height of the package in cms. Required; must be at least 0.5.
            currency (str): The currency of the order. Possible values are INR, USD, GBP, EUR, AUD, CAD, SAR, AED, SGD.
            terms_of_invoice (str): Incoterm of the invoice: FOB, CIF, DDP or DDU. Defaults to CIF when empty.
            pickup_location (str): The name of the pickup location added in your Shiprocket account. This cannot be a new
                location. Send the pickup code (nickname) of an active pickup location; an unknown or inactive name is refused
                and the response lists your pickup locations.
            billing_phone (str): The phone number of the billing customer. Required: exactly 10 digits for an Indian billing
                address, numeric for other countries.
            isd_code (str | Unset):
            billing_isd_code (str | Unset): ISD code of the billing phone, for example 91. Defaults to the billing country's
                code.
            channel_id (int | Unset): Mention this in case you need to assign the order to a particular channel. Default is
                'Custom'. An unknown or inactive channel id is rejected with 400 'Given channel id does not exist'.
            billing_address_2 (str | Unset): Further address details of the billed customer. Line 1 and line 2 together may
                not exceed 190 characters.
            landmark (str | Unset):
            shipping_customer_name (str | Unset): Name of the customer the order is shipped to. Required in case billing is
                not same as shipping (Indian delivery addresses).
            shipping_last_name (str | Unset): Last name of the shipping customer.
            shipping_address (str | Unset): Address of the Shipping customer. Required in case billing is not same as
                shipping (rule enforced for Indian delivery addresses). Line 1 and line 2 together may not exceed 190
                characters.
            shipping_address_2 (str | Unset): Further address details of shipping customer. Line 1 and line 2 together may
                not exceed 190 characters.
            shipping_city (str | Unset): Shipping address city. Required in case billing is not same as shipping (Indian
                delivery addresses); max 40 characters.
            order_type (int | str | Unset): Key to differentiate between Essentials or Non Essentials shipments. Send
                `ESSENTIALS` (or `1`) or `NON ESSENTIALS` (or `0`); the words are not case sensitive. Blank values are allowed;
                any other value is refused with 400 'Order type should be ESSENTIALS or NON ESSENTIALS.'

                Allowed values: 0, 1, "ESSENTIALS", "NON ESSENTIALS".
            shipping_country (str | Unset): Shipping address country. Required in case billing is not same as shipping. Any
                country other than India makes the order international: only Prepaid is allowed and the item HSN codes become
                mandatory; an unknown country name is rejected with 400.
            shipping_pincode (str | Unset): Shipping address pincode. Required in case billing is not same as shipping: a
                6-digit number for India; for other countries up to 20 characters when that country uses postcodes.
            shipping_state (str | Unset): Shipping address state. Required in case billing is not same as shipping (Indian
                delivery addresses).
            shipping_email (str | Unset): Email of the shipping customer. Defaults to noreply@shiprocket.com when left
                empty.
            product_category (str | Unset):
            shipping_phone (str | Unset): Phone no. of the shipping customer. Required in case billing is not same as
                shipping: 10 digits for India, numeric for other countries.
            billing_alternate_phone (str | Unset): Alternate phone number of the billing customer: 10 digits for India,
                numeric for other countries.
            shipping_charges (float | Unset): Shipping charges if any in Rupee.
            giftwrap_charges (float | Unset): Giftwrap charges if any in Rupee.
            transaction_charges (float | Unset): Transaction charges if any in Rupee.
            total_discount (float | Unset): The total discount amount in Rupee.
            pickup_location_id (float | Unset): Numeric id of the registered pickup address. For international is_self_drop
                orders it is overwritten with the company's primary pickup address.
            reseller_name (str | Unset): The 'from' name to print on the label when you ship on behalf of a reseller, in the
                format 'Reseller: [name]'.
            company_name (str | Unset): Name of the company (stored with the customer's address details).
            ewaybill_no (str | Unset): E-way bill number for the shipment, when applicable.
            customer_gstin (str | Unset): Goods and Services Tax Identification Number of the buyer.
            is_order_revamp (int | Unset): When 1, switches to the revamped rule set where shipping_* fields are mandatory
                and billing_* becomes conditional on shipping_is_billing.
            is_document (bool | Unset): Marks the shipment as a document (true/false). Note that per-item sku and
                selling_price are required only when is_document is explicitly 0 — omitting the field also skips those checks.
            delivery_challan (bool | Unset):
            order_tag (str | Unset):
            purpose_of_shipment (CreateInternationalOrderBodyPurposeOfShipment | Unset): The purpose of the shipment: 0 -
                gift, 1 - sample, 2 - commercial, 3 - cargo (the names Gift, Sample, Commercial and Cargo are also accepted).
                Commercial makes the item HSN codes mandatory.
            reason_of_export (int | Unset): The reason for the export. Possible values are 0 - BONAFIDE_SAMPLE, 1 - SAMPLE,
                2 - GIFT, 3 - COMMERCIAL. Not used by the API at present.
            commodity (bool | Unset): Indicates if the order is a commodity or not: true/yes/1 stores true, anything else
                false.
            mies (bool | Unset):
            igst_payment_status (str | Unset): IGST payment status for the export: 'A' - not applicable, 'B' - LUT or export
                under bond, 'C' - export against payment of IGST. With 'C' the items must carry tax unless they are books (400
                otherwise).
            is_insurance_opt (bool | Unset): Send true to opt in to shipment insurance. The insurance checks (availability
                on your account, order value range) run on the hyperlocal path; sending it together with quick_drop_addresses
                (multi-drop) raises a 422 regardless of destination.
            pickup_code (str | Unset): Optional pickup code.
            pickup_address (CreateInternationalOrderBodyPickupAddress | Unset): Not used for international orders beyond
                skipping the check for a saved pickup address; send `pickup_location` instead.
            billing_email (str | Unset): Email address of the billed customer. Optional: when empty a placeholder address is
                stored.
            billing_country_iso (str | Unset): ISO-2 code of the billing country; when present it is used instead of the
                name to identify the country and whether it uses postcodes.
            shipping_country_iso (str | Unset): ISO-2 code of the destination country, used to resolve postcode requirements
                when shipping_is_billing is 0.
            skip_dimensions (bool | Unset): When present and truthy, length/breadth/height drop their required and gte:0.5
                constraints. Forced to 1 internally for hyperlocal orders.
            skip_weight (bool | Unset): When present and truthy, weight drops its required/gt:0 constraints.
            international_order_type (int | Unset): International order type selector. CargoX values (B2B air, ocean FCL,
                ocean LCL) enable the B2B SKU-distinctness, cargo clearance and US HTS-code checks and the B2B quote request;
                ocean FCL/LCL additionally use the marine rule set, which relaxes the HSN/SKU/HTS/dimension rules.
            ioss (str | Unset): Required when shipping to the EU: the IOSS number, starting with `IM` followed by at least
                10 digits. Not needed for other destinations.
            is_self_drop (bool | Unset): International self-drop flag; when set, pickup_location_id is overwritten with the
                company's primary pickup address id.
            franchise_seller_id (int | Unset): Offline franchise seller id; for non-India shipping countries it is validated
                to exist for the caller's company (nullable, 0 allowed).
            channel_invoice_no (str | Unset): Invoice number from the source channel. For non-India shipping countries it is
                optional, up to 30 characters of letters, digits, `/` and `-`, and must not already be used on another shipment
                of your account. No checks for India.
            channel_invoice_date (datetime.date | Unset): Invoice date from the source channel; for non-India shipping
                countries it must be a date within the last year and before tomorrow (nullable).
            payment_transaction_id (str | Unset): International payment reference; when either this or website_url is
                supplied, both become required (this one min 1 / max 10).
            website_url (str | Unset): Seller website URL; when either this or payment_transaction_id is supplied, both
                become required (this one min 5 / max 50).
            invoice_url (str | Unset):
            package_count (int | Unset): Number of packages. The 2-to-20 limit applies only to domestic orders, so it is not
                validated on an international payload.
            partial_cod_collected (float | Unset): Amount already collected for a partial-COD order; must be non-negative
                and strictly less than sub_total, otherwise a 400 business error is raised before the rule set is built.
            reference_purchase_id (str | Unset): Marketplace purchase reference; a 'string' rule is only added for Etsy
                vendor tokens.
            box_name (str | Unset): Packaging box name. When sent, it must be 2 to 50 characters.
            document_details (CreateInternationalOrderBodyDocumentDetails | Unset):
            lut_number (str | Unset): LUT number for CargoX B2B orders; saved with the carrier in the background after
                creation.
            lut_attachments (list[str] | Unset): Attachments accompanying lut_number.
            franchisee_seller (CreateInternationalOrderBodyFranchiseeSeller | Unset): Offline franchisee seller block; its
                documents array is validated (document regex / AD code length) before the rule set runs and raises a 422 on
                failure.
            shipping_method (str | Unset): Shipping method selector. 'B2B' blanks out the
                order_items/sub_total/weight/dimension rules entirely; 'hyperlocal' switches to the quick/hyperlocal rule branch
                (not applicable to international payloads).
            verbose (bool | Unset):
            comment (str | Unset): Free-text note stored as the order comment. Defaults to "Custom Order" when omitted. To
                add a 'From' field to the shipment, enter the name in the format 'Reseller: [name]'.
            eori (str | Unset): Required when shipping to the United Kingdom: the EORI number. Not needed for other
                destinations.
            invoice_number (str | Unset): Your invoice number for the shipment. On international orders it must be unique
                for your account; a duplicate is ignored and the shipment is created without it.
     """

    order_id: str
    order_date: datetime.datetime
    billing_customer_name: str
    billing_last_name: str
    billing_address: str
    billing_city: str
    billing_state: str
    billing_country: str
    billing_pincode: str
    shipping_is_billing: bool
    order_items: list[InternationalOrderItem]
    payment_method: str
    sub_total: float
    weight: float
    length: float
    breadth: float
    height: float
    currency: str
    terms_of_invoice: str
    pickup_location: str
    billing_phone: str
    isd_code: str | Unset = UNSET
    billing_isd_code: str | Unset = UNSET
    channel_id: int | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    landmark: str | Unset = UNSET
    shipping_customer_name: str | Unset = UNSET
    shipping_last_name: str | Unset = UNSET
    shipping_address: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_city: str | Unset = UNSET
    order_type: int | str | Unset = UNSET
    shipping_country: str | Unset = UNSET
    shipping_pincode: str | Unset = UNSET
    shipping_state: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    product_category: str | Unset = UNSET
    shipping_phone: str | Unset = UNSET
    billing_alternate_phone: str | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    total_discount: float | Unset = UNSET
    pickup_location_id: float | Unset = UNSET
    reseller_name: str | Unset = UNSET
    company_name: str | Unset = UNSET
    ewaybill_no: str | Unset = UNSET
    customer_gstin: str | Unset = UNSET
    is_order_revamp: int | Unset = UNSET
    is_document: bool | Unset = UNSET
    delivery_challan: bool | Unset = UNSET
    order_tag: str | Unset = UNSET
    purpose_of_shipment: CreateInternationalOrderBodyPurposeOfShipment | Unset = UNSET
    reason_of_export: int | Unset = UNSET
    commodity: bool | Unset = UNSET
    mies: bool | Unset = UNSET
    igst_payment_status: str | Unset = UNSET
    is_insurance_opt: bool | Unset = UNSET
    pickup_code: str | Unset = UNSET
    pickup_address: CreateInternationalOrderBodyPickupAddress | Unset = UNSET
    billing_email: str | Unset = UNSET
    billing_country_iso: str | Unset = UNSET
    shipping_country_iso: str | Unset = UNSET
    skip_dimensions: bool | Unset = UNSET
    skip_weight: bool | Unset = UNSET
    international_order_type: int | Unset = UNSET
    ioss: str | Unset = UNSET
    is_self_drop: bool | Unset = UNSET
    franchise_seller_id: int | Unset = UNSET
    channel_invoice_no: str | Unset = UNSET
    channel_invoice_date: datetime.date | Unset = UNSET
    payment_transaction_id: str | Unset = UNSET
    website_url: str | Unset = UNSET
    invoice_url: str | Unset = UNSET
    package_count: int | Unset = UNSET
    partial_cod_collected: float | Unset = UNSET
    reference_purchase_id: str | Unset = UNSET
    box_name: str | Unset = UNSET
    document_details: CreateInternationalOrderBodyDocumentDetails | Unset = UNSET
    lut_number: str | Unset = UNSET
    lut_attachments: list[str] | Unset = UNSET
    franchisee_seller: CreateInternationalOrderBodyFranchiseeSeller | Unset = UNSET
    shipping_method: str | Unset = UNSET
    verbose: bool | Unset = UNSET
    comment: str | Unset = UNSET
    eori: str | Unset = UNSET
    invoice_number: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_international_order_body_document_details import CreateInternationalOrderBodyDocumentDetails # noqa: PLC0415
        from ..models.create_international_order_body_franchisee_seller import CreateInternationalOrderBodyFranchiseeSeller # noqa: PLC0415
        from ..models.create_international_order_body_pickup_address import CreateInternationalOrderBodyPickupAddress # noqa: PLC0415
        from ..models.international_order_item import InternationalOrderItem # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date.isoformat()

        billing_customer_name = self.billing_customer_name

        billing_last_name = self.billing_last_name

        billing_address = self.billing_address

        billing_city = self.billing_city

        billing_state = self.billing_state

        billing_country = self.billing_country

        billing_pincode = self.billing_pincode

        shipping_is_billing = self.shipping_is_billing

        order_items = []
        for order_items_item_data in self.order_items:
            order_items_item = order_items_item_data.to_dict()
            order_items.append(order_items_item)



        payment_method = self.payment_method

        sub_total = self.sub_total

        weight = self.weight

        length = self.length

        breadth = self.breadth

        height = self.height

        currency = self.currency

        terms_of_invoice = self.terms_of_invoice

        pickup_location = self.pickup_location

        billing_phone = self.billing_phone

        isd_code = self.isd_code

        billing_isd_code = self.billing_isd_code

        channel_id = self.channel_id

        billing_address_2 = self.billing_address_2

        landmark = self.landmark

        shipping_customer_name = self.shipping_customer_name

        shipping_last_name = self.shipping_last_name

        shipping_address = self.shipping_address

        shipping_address_2 = self.shipping_address_2

        shipping_city = self.shipping_city

        order_type: int | str | Unset
        if isinstance(self.order_type, Unset):
            order_type = UNSET
        else:
            order_type = self.order_type

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_state = self.shipping_state

        shipping_email = self.shipping_email

        product_category = self.product_category

        shipping_phone = self.shipping_phone

        billing_alternate_phone = self.billing_alternate_phone

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        transaction_charges = self.transaction_charges

        total_discount = self.total_discount

        pickup_location_id = self.pickup_location_id

        reseller_name = self.reseller_name

        company_name = self.company_name

        ewaybill_no = self.ewaybill_no

        customer_gstin = self.customer_gstin

        is_order_revamp = self.is_order_revamp

        is_document = self.is_document

        delivery_challan = self.delivery_challan

        order_tag = self.order_tag

        purpose_of_shipment: int | Unset = UNSET
        if not isinstance(self.purpose_of_shipment, Unset):
            purpose_of_shipment = self.purpose_of_shipment


        reason_of_export = self.reason_of_export

        commodity = self.commodity

        mies = self.mies

        igst_payment_status = self.igst_payment_status

        is_insurance_opt = self.is_insurance_opt

        pickup_code = self.pickup_code

        pickup_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pickup_address, Unset):
            pickup_address = self.pickup_address.to_dict()

        billing_email = self.billing_email

        billing_country_iso = self.billing_country_iso

        shipping_country_iso = self.shipping_country_iso

        skip_dimensions = self.skip_dimensions

        skip_weight = self.skip_weight

        international_order_type = self.international_order_type

        ioss = self.ioss

        is_self_drop = self.is_self_drop

        franchise_seller_id = self.franchise_seller_id

        channel_invoice_no = self.channel_invoice_no

        channel_invoice_date: str | Unset = UNSET
        if not isinstance(self.channel_invoice_date, Unset):
            channel_invoice_date = self.channel_invoice_date.isoformat()

        payment_transaction_id = self.payment_transaction_id

        website_url = self.website_url

        invoice_url = self.invoice_url

        package_count = self.package_count

        partial_cod_collected = self.partial_cod_collected

        reference_purchase_id = self.reference_purchase_id

        box_name = self.box_name

        document_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.document_details, Unset):
            document_details = self.document_details.to_dict()

        lut_number = self.lut_number

        lut_attachments: list[str] | Unset = UNSET
        if not isinstance(self.lut_attachments, Unset):
            lut_attachments = self.lut_attachments



        franchisee_seller: dict[str, Any] | Unset = UNSET
        if not isinstance(self.franchisee_seller, Unset):
            franchisee_seller = self.franchisee_seller.to_dict()

        shipping_method = self.shipping_method

        verbose = self.verbose

        comment = self.comment

        eori = self.eori

        invoice_number = self.invoice_number


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_date": order_date,
            "billing_customer_name": billing_customer_name,
            "billing_last_name": billing_last_name,
            "billing_address": billing_address,
            "billing_city": billing_city,
            "billing_state": billing_state,
            "billing_country": billing_country,
            "billing_pincode": billing_pincode,
            "shipping_is_billing": shipping_is_billing,
            "order_items": order_items,
            "payment_method": payment_method,
            "sub_total": sub_total,
            "weight": weight,
            "length": length,
            "breadth": breadth,
            "height": height,
            "currency": currency,
            "Terms_Of_Invoice": terms_of_invoice,
            "pickup_location": pickup_location,
            "billing_phone": billing_phone,
        })
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if billing_isd_code is not UNSET:
            field_dict["billing_isd_code"] = billing_isd_code
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if billing_address_2 is not UNSET:
            field_dict["billing_address_2"] = billing_address_2
        if landmark is not UNSET:
            field_dict["landmark"] = landmark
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
        if billing_alternate_phone is not UNSET:
            field_dict["billing_alternate_phone"] = billing_alternate_phone
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if transaction_charges is not UNSET:
            field_dict["transaction_charges"] = transaction_charges
        if total_discount is not UNSET:
            field_dict["total_discount"] = total_discount
        if pickup_location_id is not UNSET:
            field_dict["pickup_location_id"] = pickup_location_id
        if reseller_name is not UNSET:
            field_dict["reseller_name"] = reseller_name
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if ewaybill_no is not UNSET:
            field_dict["ewaybill_no"] = ewaybill_no
        if customer_gstin is not UNSET:
            field_dict["customer_gstin"] = customer_gstin
        if is_order_revamp is not UNSET:
            field_dict["is_order_revamp"] = is_order_revamp
        if is_document is not UNSET:
            field_dict["is_document"] = is_document
        if delivery_challan is not UNSET:
            field_dict["delivery_challan"] = delivery_challan
        if order_tag is not UNSET:
            field_dict["order_tag"] = order_tag
        if purpose_of_shipment is not UNSET:
            field_dict["purpose_of_shipment"] = purpose_of_shipment
        if reason_of_export is not UNSET:
            field_dict["reasonOfExport"] = reason_of_export
        if commodity is not UNSET:
            field_dict["commodity"] = commodity
        if mies is not UNSET:
            field_dict["mies"] = mies
        if igst_payment_status is not UNSET:
            field_dict["igstPaymentStatus"] = igst_payment_status
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if pickup_code is not UNSET:
            field_dict["pickup_code"] = pickup_code
        if pickup_address is not UNSET:
            field_dict["pickup_address"] = pickup_address
        if billing_email is not UNSET:
            field_dict["billing_email"] = billing_email
        if billing_country_iso is not UNSET:
            field_dict["billing_country_iso"] = billing_country_iso
        if shipping_country_iso is not UNSET:
            field_dict["shipping_country_iso"] = shipping_country_iso
        if skip_dimensions is not UNSET:
            field_dict["skip_dimensions"] = skip_dimensions
        if skip_weight is not UNSET:
            field_dict["skip_weight"] = skip_weight
        if international_order_type is not UNSET:
            field_dict["international_order_type"] = international_order_type
        if ioss is not UNSET:
            field_dict["ioss"] = ioss
        if is_self_drop is not UNSET:
            field_dict["is_self_drop"] = is_self_drop
        if franchise_seller_id is not UNSET:
            field_dict["franchise_seller_id"] = franchise_seller_id
        if channel_invoice_no is not UNSET:
            field_dict["channel_invoice_no"] = channel_invoice_no
        if channel_invoice_date is not UNSET:
            field_dict["channel_invoice_date"] = channel_invoice_date
        if payment_transaction_id is not UNSET:
            field_dict["payment_transaction_id"] = payment_transaction_id
        if website_url is not UNSET:
            field_dict["website_url"] = website_url
        if invoice_url is not UNSET:
            field_dict["invoice_url"] = invoice_url
        if package_count is not UNSET:
            field_dict["package_count"] = package_count
        if partial_cod_collected is not UNSET:
            field_dict["partial_cod_collected"] = partial_cod_collected
        if reference_purchase_id is not UNSET:
            field_dict["reference_purchase_id"] = reference_purchase_id
        if box_name is not UNSET:
            field_dict["box_name"] = box_name
        if document_details is not UNSET:
            field_dict["document_details"] = document_details
        if lut_number is not UNSET:
            field_dict["lut_number"] = lut_number
        if lut_attachments is not UNSET:
            field_dict["lut_attachments"] = lut_attachments
        if franchisee_seller is not UNSET:
            field_dict["franchisee_seller"] = franchisee_seller
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if verbose is not UNSET:
            field_dict["verbose"] = verbose
        if comment is not UNSET:
            field_dict["comment"] = comment
        if eori is not UNSET:
            field_dict["eori"] = eori
        if invoice_number is not UNSET:
            field_dict["invoice_number"] = invoice_number

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_international_order_body_document_details import CreateInternationalOrderBodyDocumentDetails # noqa: PLC0415
        from ..models.create_international_order_body_franchisee_seller import CreateInternationalOrderBodyFranchiseeSeller # noqa: PLC0415
        from ..models.create_international_order_body_pickup_address import CreateInternationalOrderBodyPickupAddress # noqa: PLC0415
        from ..models.international_order_item import InternationalOrderItem # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = datetime.datetime.fromisoformat(d.pop("order_date"))




        billing_customer_name = d.pop("billing_customer_name")

        billing_last_name = d.pop("billing_last_name")

        billing_address = d.pop("billing_address")

        billing_city = d.pop("billing_city")

        billing_state = d.pop("billing_state")

        billing_country = d.pop("billing_country")

        billing_pincode = d.pop("billing_pincode")

        shipping_is_billing = d.pop("shipping_is_billing")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = InternationalOrderItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        payment_method = d.pop("payment_method")

        sub_total = d.pop("sub_total")

        weight = d.pop("weight")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        currency = d.pop("currency")

        terms_of_invoice = d.pop("Terms_Of_Invoice")

        pickup_location = d.pop("pickup_location")

        billing_phone = d.pop("billing_phone")

        isd_code = d.pop("isd_code", UNSET)

        billing_isd_code = d.pop("billing_isd_code", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        billing_address_2 = d.pop("billing_address_2", UNSET)

        landmark = d.pop("landmark", UNSET)

        shipping_customer_name = d.pop("shipping_customer_name", UNSET)

        shipping_last_name = d.pop("shipping_last_name", UNSET)

        shipping_address = d.pop("shipping_address", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_city = d.pop("shipping_city", UNSET)

        def _parse_order_type(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        order_type = _parse_order_type(d.pop("order_type", UNSET))


        shipping_country = d.pop("shipping_country", UNSET)

        shipping_pincode = d.pop("shipping_pincode", UNSET)

        shipping_state = d.pop("shipping_state", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        product_category = d.pop("product_category", UNSET)

        shipping_phone = d.pop("shipping_phone", UNSET)

        billing_alternate_phone = d.pop("billing_alternate_phone", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        pickup_location_id = d.pop("pickup_location_id", UNSET)

        reseller_name = d.pop("reseller_name", UNSET)

        company_name = d.pop("company_name", UNSET)

        ewaybill_no = d.pop("ewaybill_no", UNSET)

        customer_gstin = d.pop("customer_gstin", UNSET)

        is_order_revamp = d.pop("is_order_revamp", UNSET)

        is_document = d.pop("is_document", UNSET)

        delivery_challan = d.pop("delivery_challan", UNSET)

        order_tag = d.pop("order_tag", UNSET)

        _purpose_of_shipment = d.pop("purpose_of_shipment", UNSET)
        purpose_of_shipment: CreateInternationalOrderBodyPurposeOfShipment | Unset
        if isinstance(_purpose_of_shipment,  Unset):
            purpose_of_shipment = UNSET
        else:
            purpose_of_shipment = check_create_international_order_body_purpose_of_shipment(_purpose_of_shipment)




        reason_of_export = d.pop("reasonOfExport", UNSET)

        commodity = d.pop("commodity", UNSET)

        mies = d.pop("mies", UNSET)

        igst_payment_status = d.pop("igstPaymentStatus", UNSET)

        is_insurance_opt = d.pop("is_insurance_opt", UNSET)

        pickup_code = d.pop("pickup_code", UNSET)

        _pickup_address = d.pop("pickup_address", UNSET)
        pickup_address: CreateInternationalOrderBodyPickupAddress | Unset
        if isinstance(_pickup_address,  Unset):
            pickup_address = UNSET
        else:
            pickup_address = CreateInternationalOrderBodyPickupAddress.from_dict(_pickup_address)




        billing_email = d.pop("billing_email", UNSET)

        billing_country_iso = d.pop("billing_country_iso", UNSET)

        shipping_country_iso = d.pop("shipping_country_iso", UNSET)

        skip_dimensions = d.pop("skip_dimensions", UNSET)

        skip_weight = d.pop("skip_weight", UNSET)

        international_order_type = d.pop("international_order_type", UNSET)

        ioss = d.pop("ioss", UNSET)

        is_self_drop = d.pop("is_self_drop", UNSET)

        franchise_seller_id = d.pop("franchise_seller_id", UNSET)

        channel_invoice_no = d.pop("channel_invoice_no", UNSET)

        _channel_invoice_date = d.pop("channel_invoice_date", UNSET)
        channel_invoice_date: datetime.date | Unset
        if isinstance(_channel_invoice_date,  Unset):
            channel_invoice_date = UNSET
        else:
            channel_invoice_date = datetime.date.fromisoformat(_channel_invoice_date)




        payment_transaction_id = d.pop("payment_transaction_id", UNSET)

        website_url = d.pop("website_url", UNSET)

        invoice_url = d.pop("invoice_url", UNSET)

        package_count = d.pop("package_count", UNSET)

        partial_cod_collected = d.pop("partial_cod_collected", UNSET)

        reference_purchase_id = d.pop("reference_purchase_id", UNSET)

        box_name = d.pop("box_name", UNSET)

        _document_details = d.pop("document_details", UNSET)
        document_details: CreateInternationalOrderBodyDocumentDetails | Unset
        if isinstance(_document_details,  Unset):
            document_details = UNSET
        else:
            document_details = CreateInternationalOrderBodyDocumentDetails.from_dict(_document_details)




        lut_number = d.pop("lut_number", UNSET)

        lut_attachments = cast(list[str], d.pop("lut_attachments", UNSET))


        _franchisee_seller = d.pop("franchisee_seller", UNSET)
        franchisee_seller: CreateInternationalOrderBodyFranchiseeSeller | Unset
        if isinstance(_franchisee_seller,  Unset):
            franchisee_seller = UNSET
        else:
            franchisee_seller = CreateInternationalOrderBodyFranchiseeSeller.from_dict(_franchisee_seller)




        shipping_method = d.pop("shipping_method", UNSET)

        verbose = d.pop("verbose", UNSET)

        comment = d.pop("comment", UNSET)

        eori = d.pop("eori", UNSET)

        invoice_number = d.pop("invoice_number", UNSET)

        create_international_order_body = cls(
            order_id=order_id,
            order_date=order_date,
            billing_customer_name=billing_customer_name,
            billing_last_name=billing_last_name,
            billing_address=billing_address,
            billing_city=billing_city,
            billing_state=billing_state,
            billing_country=billing_country,
            billing_pincode=billing_pincode,
            shipping_is_billing=shipping_is_billing,
            order_items=order_items,
            payment_method=payment_method,
            sub_total=sub_total,
            weight=weight,
            length=length,
            breadth=breadth,
            height=height,
            currency=currency,
            terms_of_invoice=terms_of_invoice,
            pickup_location=pickup_location,
            billing_phone=billing_phone,
            isd_code=isd_code,
            billing_isd_code=billing_isd_code,
            channel_id=channel_id,
            billing_address_2=billing_address_2,
            landmark=landmark,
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
            billing_alternate_phone=billing_alternate_phone,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            transaction_charges=transaction_charges,
            total_discount=total_discount,
            pickup_location_id=pickup_location_id,
            reseller_name=reseller_name,
            company_name=company_name,
            ewaybill_no=ewaybill_no,
            customer_gstin=customer_gstin,
            is_order_revamp=is_order_revamp,
            is_document=is_document,
            delivery_challan=delivery_challan,
            order_tag=order_tag,
            purpose_of_shipment=purpose_of_shipment,
            reason_of_export=reason_of_export,
            commodity=commodity,
            mies=mies,
            igst_payment_status=igst_payment_status,
            is_insurance_opt=is_insurance_opt,
            pickup_code=pickup_code,
            pickup_address=pickup_address,
            billing_email=billing_email,
            billing_country_iso=billing_country_iso,
            shipping_country_iso=shipping_country_iso,
            skip_dimensions=skip_dimensions,
            skip_weight=skip_weight,
            international_order_type=international_order_type,
            ioss=ioss,
            is_self_drop=is_self_drop,
            franchise_seller_id=franchise_seller_id,
            channel_invoice_no=channel_invoice_no,
            channel_invoice_date=channel_invoice_date,
            payment_transaction_id=payment_transaction_id,
            website_url=website_url,
            invoice_url=invoice_url,
            package_count=package_count,
            partial_cod_collected=partial_cod_collected,
            reference_purchase_id=reference_purchase_id,
            box_name=box_name,
            document_details=document_details,
            lut_number=lut_number,
            lut_attachments=lut_attachments,
            franchisee_seller=franchisee_seller,
            shipping_method=shipping_method,
            verbose=verbose,
            comment=comment,
            eori=eori,
            invoice_number=invoice_number,
        )


        create_international_order_body.additional_properties = d
        return create_international_order_body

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
