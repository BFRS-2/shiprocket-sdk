from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_order_body_lang import check_create_order_body_lang
from ..models.create_order_body_lang import CreateOrderBodyLang
from ..models.create_order_body_order_type import check_create_order_body_order_type
from ..models.create_order_body_order_type import CreateOrderBodyOrderType
from ..models.create_order_body_shipping_mode import check_create_order_body_shipping_mode
from ..models.create_order_body_shipping_mode import CreateOrderBodyShippingMode
from ..models.create_order_body_terms_of_invoice import check_create_order_body_terms_of_invoice
from ..models.create_order_body_terms_of_invoice import CreateOrderBodyTermsOfInvoice
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.create_order_body_franchisee_seller import CreateOrderBodyFranchiseeSeller
  from ..models.create_order_body_pickup_address import CreateOrderBodyPickupAddress
  from ..models.create_order_body_quick_drop_addresses_item import CreateOrderBodyQuickDropAddressesItem
  from ..models.order_item import OrderItem





T = TypeVar("T", bound="CreateOrderBody")



@_attrs_define
class CreateOrderBody:
    """ 
        Attributes:
            order_id (str): The order id you want to specify to the order. Max char: 50. It cannot start with ?, ! or = and
                cannot contain + \\ , * ^ % (so it is safest to use letters, digits and hyphens). If the id already exists on
                the same channel, the existing order is returned instead of a new one being created.
            order_date (str): The date of order creation in yyyy-mm-dd format. Time is additional (for example 2019-07-24
                11:11). The date cannot be more than 6 months before today.
            pickup_location (str): The name of the pickup location added in your Shiprocket account. This cannot be a new
                location. Send the pickup code (nickname) of an active pickup location; an unknown or inactive name is refused
                and the response lists your pickup locations.
            payment_method (str): The method of payment. Can be either COD (Cash on delivery) Or Prepaid. Required.
                International orders (shipping country other than India) must be Prepaid.
            sub_total (float): Calculated sub total amount in Rupee after deductions. Required. For a document order
                (is_document = 1) Shiprocket sets the value itself and ignores what you send.
            shipping_is_billing (bool): Whether the shipping address is the same as billing address. 1 or 'true' for yes and
                0 or 'false' for no. Required. When it is 0/false the shipping phone becomes required and, for an Indian
                delivery address, the shipping name, address, city, state, country, pincode and email as well.
            billing_customer_name (str): First name of the billed customer. Required.
            billing_last_name (str): Last name of the billed customer. Required key; the value may be empty.
            billing_email (str): Email address of the billed customer.
            billing_address (str): Address details of the billed customer. Required. Address line 1 and line 2 together must
                be between 3 and 190 characters.
            billing_city (str): Billing address city. Max char: 30.
            billing_state (str): Billing address state. Required.
            billing_country (str): Billing address country. Required.
            billing_pincode (str): Pincode of the billing address. For India a 6-digit number (100000 or more); for other
                countries required, up to 20 characters.
            billing_phone (str): The phone number of the billing customer. Required: exactly 10 digits for an Indian billing
                address, numeric for other countries. A number made of one repeated digit is rejected.
            length (float): The length of the package in cms. Required; must be at least 0.5.
            breadth (float): The breadth of the package in cms. Required; must be at least 0.5.
            height (float): The height of the package in cms. Required; must be at least 0.5.
            weight (float): The weight of the package in kgs. Required; more than 0 and at most 1000 (10000 for
                international orders). Required for document orders.
            order_items (list[OrderItem]): List of items and their relevant fields in the form of Array. Required. The same
                SKU cannot appear twice (unless it is a document order).
            pickup_code (str | Unset): Pickup code.
            pickup_location_id (int | Unset): Numeric id of an existing pickup location.
            pickup_address (CreateOrderBodyPickupAddress | Unset): Pickup address details, used to create a pickup location
                for hyperlocal orders when neither pickup_location nor pickup_location_id is sent. If your account has no saved
                pickup address and this is absent, the order is refused with 'Please add billing/shipping address first'.
            channel_id (int | Unset): Mention this in case you need to assign the order to a particular channel. Default is
                'Custom'. An unknown or inactive channel id is rejected with 400 'Given channel id does not exist'.
            shipping_charges (float | Unset): Shipping charges if any in Rupee.
            giftwrap_charges (float | Unset): Giftwrap charges if any in Rupee.
            transaction_charges (float | Unset): Transaction charges if any in Rupee.
            total_discount (float | Unset): The total discount amount in Rupee.
            partial_cod_collected (float | Unset): Amount already collected for partial COD; must be >= 0 and less than
                sub_total, otherwise a 'partial_cod_collected' custom error is raised.
            is_document (bool | Unset): To create a document order: 1 or 0. Weight is then required, and document shipments
                over 5 kg are rejected.
            invoice_url (str | Unset): Invoice URL; must not point to a PDF ('Unsupported file extension!' otherwise).
            order_tag (str | Unset): To add tags to your orders, for example 'abc, xyz'.
            shipping_plan (str | Unset): Optional shipping plan; when present at root or inside an order item it is copied
                into order_tag (order item value wins).
            shipping_method (str | Unset): Shipping method. Use HL for hyperlocal shipments: dimensions are then not
                required, the weight defaults to 0.5 kg and latitude/longitude become required. Use B2B for B2B shipments:
                items, dimensions, weight and sub total are then not validated. Other accepted values are SL and CC.
            package_count (int | Unset): Number of packages for domestic multi-package orders, 2 to 20. Not validated for
                international orders.
            billing_address_2 (str | Unset): Further address details of the billed customer. Line 1 and line 2 together may
                not exceed 190 characters.
            billing_alternate_phone (str | Unset): Alternate phone number of the billing customer: 10 digits for India,
                numeric for other countries.
            shipping_customer_name (str | Unset): Name of the customer the order is shipped to. Required in case billing is
                not same as shipping (Indian delivery addresses).
            shipping_last_name (str | Unset): Shipping customer last name (string).
            shipping_email (str | Unset): Email of the shipping customer. Defaults to noreply@shiprocket.com when left
                empty.
            shipping_address (str | Unset): Address of the Shipping customer. Required in case billing is not same as
                shipping (Indian delivery addresses). Address line 1 and line 2 together must be between 3 and 190 characters.
            shipping_address_2 (str | Unset): Further address details of shipping customer. Line 1 and line 2 together may
                not exceed 190 characters.
            shipping_city (str | Unset): Shipping address city. Required in case billing is not same as shipping (Indian
                delivery addresses); max 40 characters.
            shipping_state (str | Unset): Shipping address state. Required in case billing is not same as shipping (Indian
                delivery addresses).
            shipping_country (str | Unset): Shipping address country. Required in case billing is not same as shipping. Any
                country other than India makes the order international (only Prepaid is then allowed); an unknown country name
                is rejected with 400.
            shipping_pincode (str | Unset): Shipping address pincode. Required in case billing is not same as shipping: a
                6-digit number (100000 or more) for India; for other countries up to 20 characters when that country uses
                postcodes.
            shipping_phone (str | Unset): Shipping phone. Required when `shipping_is_billing` is false: 10 digits for India,
                numeric for other countries.
            shipping_country_iso (str | Unset): Optional ISO-2 alternative to shipping_country.
            billing_country_iso (str | Unset): Optional ISO-2 alternative to billing_country.
            latitude (float | Unset): Destination (shipping address) latitude. Mandatory in case of hyperlocal shipments.
            longitude (float | Unset): Destination (shipping address) longitude. Mandatory in case of hyperlocal shipments.
            purpose_of_shipment (int | str | Unset): Purpose of an international shipment: 0 gift, 1 sample, 2 commercial, 3
                cargo, 4 hazardous, 5 reefer, 6 ODC, 7 marine general — or the names Gift, Sample, Commercial or Cargo. Filled
                from your account preference when absent. For domestic orders a commercial purpose makes order_items[].hsn
                required; a cargo purpose requires international_order_type (400 otherwise).
            international_order_type (int | Unset): International order type. B2B, ocean FCL and ocean LCL types return
                international_b2b_quote=true (for supported destination countries). CargoX types require distinct SKUs on
                single-package orders, apply the 10-lakh cargo clearance limit and, for US destinations, an 8–10 digit hts_code.
                Marine types make hsn/sku optional, drop the length/breadth/height (and, for FCL, weight) requirements and
                validate marine_details.
            currency (str | Unset): Order currency used for international CargoX clearance-limit conversion to INR.
            terms_of_invoice (CreateOrderBodyTermsOfInvoice | Unset): International orders only. Incoterm for the shipment:
                FOB, CIF, DDP or DDU; defaults to CIF when absent (case-insensitive). DDU is rejected when the order value
                exceeds the destination country's threshold. Default: 'CIF'.
            igst_payment_status (str | Unset): International IGST payment status; when equal to the 'against IGST' value,
                items must carry tax (or book HSNs) unless the vendor is tax-non-mandatory. 'Not Applicable' with CSB5 returns
                400.
            payment_transaction_id (str | Unset): International orders: must be supplied together with website_url (both or
                neither).
            website_url (str | Unset): International orders: must be supplied together with payment_transaction_id (both or
                neither).
            channel_invoice_no (str | Unset): Seller invoice number. For a non-India shipping_country it is optional, at
                most 30 characters, letters, digits, `/`, `(`, `)` and `-` only, and must be unique on your account. For India
                it is simply optional.
            channel_invoice_date (datetime.date | Unset): Invoice date (non-India shipping_country); must be within the last
                year and before tomorrow (nullable).
            franchise_seller_id (int | Unset): Non-India shipping_country only; nullable, must reference a franchise seller
                belonging to the company.
            franchisee_seller (CreateOrderBodyFranchiseeSeller | Unset): Optional franchisee seller block containing
                offline-document metadata.
            skip_dimensions (bool | Unset): When truthy, length/breadth/height are optional; forced to 1 for hyperlocal
                orders.
            skip_weight (bool | Unset): When true, weight is optional; when explicitly false, weight is required and must be
                more than 0, with no upper limit.
            box_name (str | Unset): Optional box name; 2 to 50 characters when sent.
            is_order_revamp (int | Unset): When 1, the newer validation set applies: shipping_customer_name,
                shipping_address, shipping_city, shipping_country (and shipping_state/pincode/phone for India) are mandatory and
                billing_* fields are required only when shipping_is_billing=0.
            is_insurance_opt (bool | Unset): To secure shipments above the order value of Rs 2500. Send true to opt in to
                shipment insurance.
            quick_pickup_address_id (str | Unset): Quick pickup address id (nullable string).
            quick_delivery_address_ids (list[str] | Unset): Quick delivery address ids (nullable array of strings).
            quick_delivery_pickup_address_id (int | Unset): Quick delivery pickup address id (nullable integer).
            quick_pickup_address_type (str | Unset): Quick pickup address type (nullable string).
            quick_delivery_address_type (str | Unset): Quick delivery address type (nullable string).
            quick_drop_addresses (list[CreateOrderBodyQuickDropAddressesItem] | Unset): Multi-drop delivery addresses for
                quick orders (max 5); insurance and collect_shipping_fees are not allowed with multi-drop orders.
            pickup_otp (str | Unset): 4-digit pickup OTP for hyperlocal orders; optional, numeric.
            surge_fees (float | Unset): Surge fees for hyperlocal orders (nullable numeric).
            search_rider_for (int | Unset): Seconds to search for a rider on external hyperlocal orders.
            collect_shipping_fees (bool | Unset): Whether shipping fees are collected from the customer on hyperlocal orders
                (nullable boolean). Not allowed with quick_drop_addresses or with non-prepaid payment_method.
            ewaybill_no (str | Unset): E-way bill number when applicable.
            reference_purchase_id (str | Unset): Etsy reference purchase ID (vendor_code=ETSY).
            courier_category_id (str | Unset): Required string for ONDC vendor-code tokens only.
            payload_category (str | Unset): ONDC payload category.
            product_category (str | Unset): Hyperlocal product category mapping key.
            comment (str | Unset): Stored as the order comment. To add a 'From' field to the shipment, enter the name in the
                format 'Reseller: [name]'.
            reseller_name (str | Unset): The 'from' name to print on the label when you ship on behalf of a reseller or
                vendor, in the format 'Reseller: [name]'.
            company_name (str | Unset): Name of the company (stored with the customer's address details).
            billing_isd_code (str | Unset): ISD (country calling) code of the billing phone, for example `91`. Defaults to
                the billing country's code.
            customer_gstin (str | Unset): Buyer's GSTIN, stored on the shipment and printed on the invoice.
            invoice_number (str | Unset): Your invoice number for the shipment. On international orders it must be unique
                for your account.
            order_type (CreateOrderBodyOrderType | Unset): Key to differentiate between Essentials or Non Essentials
                shipments. Send `ESSENTIALS` (or `1`) or `NON ESSENTIALS` (or `0`); the words are not case sensitive. Blank
                values are allowed; any other value is refused with 400 'Order type should be ESSENTIALS or NON ESSENTIALS.'
            cod_charges (float | Unset): Cash-on-delivery charge collected from the buyer; added to the order total.
            seller_cod_charge (float | Unset): Your own COD charge for this order, applied when greater than 0. The invoice-
                line charge is only recorded for COD orders (`payment_method` = COD); on prepaid orders the value still enters
                the order total.
            invoice_date (datetime.date | Unset): Date of your invoice, `YYYY-MM-DD`. Stored as sent (no format check). To
                set the shipment invoice date on international orders send `channel_invoice_date`.
            isd_code (str | Unset): ISD (country calling) code of the shipping phone, for example `91`.
            shipping_mode (CreateOrderBodyShippingMode | Unset): Preferred shipping mode: `surface` or `express`. Case-
                insensitive. Any other value is stored unchanged and has no effect.
            personal_order (int | Unset): Send `1` to mark the order as a personal (non-commercial) shipment.
            custom_order_id (str | Unset): Your own secondary order reference; stored with the order and added as an order
                tag.
            app_order_id (str | Unset): Order id in your application; stored with the order as the API order id. Stored only
                for orders created through the external API; not validated.
            package_instructions (str | Unset): Free-text packing instructions stored with the order.
            channel_invoice_url (str | Unset): URL of the invoice you generated for this order.
            lang (CreateOrderBodyLang | Unset): Language of validation and error messages: `en` (default) or `hi`. Changes
                the language of error messages about the order itself. Field validation (422) messages are always in English,
                and an unknown language falls back to English.
            verbose (bool | Unset): Send `true` to receive validation failures as a structured 422 body (`message`,
                `errors`) instead of a 400 with a single message. Adds detail to errors about the order itself (for example
                product creation or address length); those errors may use a status other than 422. Field validation failures are
                always a 422 with `message` and `errors`.
            what3words_address (str | Unset): what3words address of the delivery location (three words separated by dots,
                for example `index.home.raft`). Stored with the order and passed to Blue Dart as an additional consignee address
                hint; other couriers ignore it.
     """

    order_id: str
    order_date: str
    pickup_location: str
    payment_method: str
    sub_total: float
    shipping_is_billing: bool
    billing_customer_name: str
    billing_last_name: str
    billing_email: str
    billing_address: str
    billing_city: str
    billing_state: str
    billing_country: str
    billing_pincode: str
    billing_phone: str
    length: float
    breadth: float
    height: float
    weight: float
    order_items: list[OrderItem]
    pickup_code: str | Unset = UNSET
    pickup_location_id: int | Unset = UNSET
    pickup_address: CreateOrderBodyPickupAddress | Unset = UNSET
    channel_id: int | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    total_discount: float | Unset = UNSET
    partial_cod_collected: float | Unset = UNSET
    is_document: bool | Unset = UNSET
    invoice_url: str | Unset = UNSET
    order_tag: str | Unset = UNSET
    shipping_plan: str | Unset = UNSET
    shipping_method: str | Unset = UNSET
    package_count: int | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    billing_alternate_phone: str | Unset = UNSET
    shipping_customer_name: str | Unset = UNSET
    shipping_last_name: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    shipping_address: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_city: str | Unset = UNSET
    shipping_state: str | Unset = UNSET
    shipping_country: str | Unset = UNSET
    shipping_pincode: str | Unset = UNSET
    shipping_phone: str | Unset = UNSET
    shipping_country_iso: str | Unset = UNSET
    billing_country_iso: str | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    purpose_of_shipment: int | str | Unset = UNSET
    international_order_type: int | Unset = UNSET
    currency: str | Unset = UNSET
    terms_of_invoice: CreateOrderBodyTermsOfInvoice | Unset = 'CIF'
    igst_payment_status: str | Unset = UNSET
    payment_transaction_id: str | Unset = UNSET
    website_url: str | Unset = UNSET
    channel_invoice_no: str | Unset = UNSET
    channel_invoice_date: datetime.date | Unset = UNSET
    franchise_seller_id: int | Unset = UNSET
    franchisee_seller: CreateOrderBodyFranchiseeSeller | Unset = UNSET
    skip_dimensions: bool | Unset = UNSET
    skip_weight: bool | Unset = UNSET
    box_name: str | Unset = UNSET
    is_order_revamp: int | Unset = UNSET
    is_insurance_opt: bool | Unset = UNSET
    quick_pickup_address_id: str | Unset = UNSET
    quick_delivery_address_ids: list[str] | Unset = UNSET
    quick_delivery_pickup_address_id: int | Unset = UNSET
    quick_pickup_address_type: str | Unset = UNSET
    quick_delivery_address_type: str | Unset = UNSET
    quick_drop_addresses: list[CreateOrderBodyQuickDropAddressesItem] | Unset = UNSET
    pickup_otp: str | Unset = UNSET
    surge_fees: float | Unset = UNSET
    search_rider_for: int | Unset = UNSET
    collect_shipping_fees: bool | Unset = UNSET
    ewaybill_no: str | Unset = UNSET
    reference_purchase_id: str | Unset = UNSET
    courier_category_id: str | Unset = UNSET
    payload_category: str | Unset = UNSET
    product_category: str | Unset = UNSET
    comment: str | Unset = UNSET
    reseller_name: str | Unset = UNSET
    company_name: str | Unset = UNSET
    billing_isd_code: str | Unset = UNSET
    customer_gstin: str | Unset = UNSET
    invoice_number: str | Unset = UNSET
    order_type: CreateOrderBodyOrderType | Unset = UNSET
    cod_charges: float | Unset = UNSET
    seller_cod_charge: float | Unset = UNSET
    invoice_date: datetime.date | Unset = UNSET
    isd_code: str | Unset = UNSET
    shipping_mode: CreateOrderBodyShippingMode | Unset = UNSET
    personal_order: int | Unset = UNSET
    custom_order_id: str | Unset = UNSET
    app_order_id: str | Unset = UNSET
    package_instructions: str | Unset = UNSET
    channel_invoice_url: str | Unset = UNSET
    lang: CreateOrderBodyLang | Unset = UNSET
    verbose: bool | Unset = UNSET
    what3words_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_order_body_franchisee_seller import CreateOrderBodyFranchiseeSeller # noqa: PLC0415
        from ..models.create_order_body_pickup_address import CreateOrderBodyPickupAddress # noqa: PLC0415
        from ..models.create_order_body_quick_drop_addresses_item import CreateOrderBodyQuickDropAddressesItem # noqa: PLC0415
        from ..models.order_item import OrderItem # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date

        pickup_location = self.pickup_location

        payment_method = self.payment_method

        sub_total = self.sub_total

        shipping_is_billing = self.shipping_is_billing

        billing_customer_name = self.billing_customer_name

        billing_last_name = self.billing_last_name

        billing_email = self.billing_email

        billing_address = self.billing_address

        billing_city = self.billing_city

        billing_state = self.billing_state

        billing_country = self.billing_country

        billing_pincode = self.billing_pincode

        billing_phone = self.billing_phone

        length = self.length

        breadth = self.breadth

        height = self.height

        weight = self.weight

        order_items = []
        for order_items_item_data in self.order_items:
            order_items_item = order_items_item_data.to_dict()
            order_items.append(order_items_item)



        pickup_code = self.pickup_code

        pickup_location_id = self.pickup_location_id

        pickup_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pickup_address, Unset):
            pickup_address = self.pickup_address.to_dict()

        channel_id = self.channel_id

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        transaction_charges = self.transaction_charges

        total_discount = self.total_discount

        partial_cod_collected = self.partial_cod_collected

        is_document = self.is_document

        invoice_url = self.invoice_url

        order_tag = self.order_tag

        shipping_plan = self.shipping_plan

        shipping_method = self.shipping_method

        package_count = self.package_count

        billing_address_2 = self.billing_address_2

        billing_alternate_phone = self.billing_alternate_phone

        shipping_customer_name = self.shipping_customer_name

        shipping_last_name = self.shipping_last_name

        shipping_email = self.shipping_email

        shipping_address = self.shipping_address

        shipping_address_2 = self.shipping_address_2

        shipping_city = self.shipping_city

        shipping_state = self.shipping_state

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_phone = self.shipping_phone

        shipping_country_iso = self.shipping_country_iso

        billing_country_iso = self.billing_country_iso

        latitude = self.latitude

        longitude = self.longitude

        purpose_of_shipment: int | str | Unset
        if isinstance(self.purpose_of_shipment, Unset):
            purpose_of_shipment = UNSET
        else:
            purpose_of_shipment = self.purpose_of_shipment

        international_order_type = self.international_order_type

        currency = self.currency

        terms_of_invoice: str | Unset = UNSET
        if not isinstance(self.terms_of_invoice, Unset):
            terms_of_invoice = self.terms_of_invoice


        igst_payment_status = self.igst_payment_status

        payment_transaction_id = self.payment_transaction_id

        website_url = self.website_url

        channel_invoice_no = self.channel_invoice_no

        channel_invoice_date: str | Unset = UNSET
        if not isinstance(self.channel_invoice_date, Unset):
            channel_invoice_date = self.channel_invoice_date.isoformat()

        franchise_seller_id = self.franchise_seller_id

        franchisee_seller: dict[str, Any] | Unset = UNSET
        if not isinstance(self.franchisee_seller, Unset):
            franchisee_seller = self.franchisee_seller.to_dict()

        skip_dimensions = self.skip_dimensions

        skip_weight = self.skip_weight

        box_name = self.box_name

        is_order_revamp = self.is_order_revamp

        is_insurance_opt = self.is_insurance_opt

        quick_pickup_address_id = self.quick_pickup_address_id

        quick_delivery_address_ids: list[str] | Unset = UNSET
        if not isinstance(self.quick_delivery_address_ids, Unset):
            quick_delivery_address_ids = self.quick_delivery_address_ids



        quick_delivery_pickup_address_id = self.quick_delivery_pickup_address_id

        quick_pickup_address_type = self.quick_pickup_address_type

        quick_delivery_address_type = self.quick_delivery_address_type

        quick_drop_addresses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quick_drop_addresses, Unset):
            quick_drop_addresses = []
            for quick_drop_addresses_item_data in self.quick_drop_addresses:
                quick_drop_addresses_item = quick_drop_addresses_item_data.to_dict()
                quick_drop_addresses.append(quick_drop_addresses_item)



        pickup_otp = self.pickup_otp

        surge_fees = self.surge_fees

        search_rider_for = self.search_rider_for

        collect_shipping_fees = self.collect_shipping_fees

        ewaybill_no = self.ewaybill_no

        reference_purchase_id = self.reference_purchase_id

        courier_category_id = self.courier_category_id

        payload_category = self.payload_category

        product_category = self.product_category

        comment = self.comment

        reseller_name = self.reseller_name

        company_name = self.company_name

        billing_isd_code = self.billing_isd_code

        customer_gstin = self.customer_gstin

        invoice_number = self.invoice_number

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type


        cod_charges = self.cod_charges

        seller_cod_charge = self.seller_cod_charge

        invoice_date: str | Unset = UNSET
        if not isinstance(self.invoice_date, Unset):
            invoice_date = self.invoice_date.isoformat()

        isd_code = self.isd_code

        shipping_mode: str | Unset = UNSET
        if not isinstance(self.shipping_mode, Unset):
            shipping_mode = self.shipping_mode


        personal_order = self.personal_order

        custom_order_id = self.custom_order_id

        app_order_id = self.app_order_id

        package_instructions = self.package_instructions

        channel_invoice_url = self.channel_invoice_url

        lang: str | Unset = UNSET
        if not isinstance(self.lang, Unset):
            lang = self.lang


        verbose = self.verbose

        what3words_address = self.what3words_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_date": order_date,
            "pickup_location": pickup_location,
            "payment_method": payment_method,
            "sub_total": sub_total,
            "shipping_is_billing": shipping_is_billing,
            "billing_customer_name": billing_customer_name,
            "billing_last_name": billing_last_name,
            "billing_email": billing_email,
            "billing_address": billing_address,
            "billing_city": billing_city,
            "billing_state": billing_state,
            "billing_country": billing_country,
            "billing_pincode": billing_pincode,
            "billing_phone": billing_phone,
            "length": length,
            "breadth": breadth,
            "height": height,
            "weight": weight,
            "order_items": order_items,
        })
        if pickup_code is not UNSET:
            field_dict["pickup_code"] = pickup_code
        if pickup_location_id is not UNSET:
            field_dict["pickup_location_id"] = pickup_location_id
        if pickup_address is not UNSET:
            field_dict["pickup_address"] = pickup_address
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if transaction_charges is not UNSET:
            field_dict["transaction_charges"] = transaction_charges
        if total_discount is not UNSET:
            field_dict["total_discount"] = total_discount
        if partial_cod_collected is not UNSET:
            field_dict["partial_cod_collected"] = partial_cod_collected
        if is_document is not UNSET:
            field_dict["is_document"] = is_document
        if invoice_url is not UNSET:
            field_dict["invoice_url"] = invoice_url
        if order_tag is not UNSET:
            field_dict["order_tag"] = order_tag
        if shipping_plan is not UNSET:
            field_dict["shippingPlan"] = shipping_plan
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if package_count is not UNSET:
            field_dict["package_count"] = package_count
        if billing_address_2 is not UNSET:
            field_dict["billing_address_2"] = billing_address_2
        if billing_alternate_phone is not UNSET:
            field_dict["billing_alternate_phone"] = billing_alternate_phone
        if shipping_customer_name is not UNSET:
            field_dict["shipping_customer_name"] = shipping_customer_name
        if shipping_last_name is not UNSET:
            field_dict["shipping_last_name"] = shipping_last_name
        if shipping_email is not UNSET:
            field_dict["shipping_email"] = shipping_email
        if shipping_address is not UNSET:
            field_dict["shipping_address"] = shipping_address
        if shipping_address_2 is not UNSET:
            field_dict["shipping_address_2"] = shipping_address_2
        if shipping_city is not UNSET:
            field_dict["shipping_city"] = shipping_city
        if shipping_state is not UNSET:
            field_dict["shipping_state"] = shipping_state
        if shipping_country is not UNSET:
            field_dict["shipping_country"] = shipping_country
        if shipping_pincode is not UNSET:
            field_dict["shipping_pincode"] = shipping_pincode
        if shipping_phone is not UNSET:
            field_dict["shipping_phone"] = shipping_phone
        if shipping_country_iso is not UNSET:
            field_dict["shipping_country_iso"] = shipping_country_iso
        if billing_country_iso is not UNSET:
            field_dict["billing_country_iso"] = billing_country_iso
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if purpose_of_shipment is not UNSET:
            field_dict["purpose_of_shipment"] = purpose_of_shipment
        if international_order_type is not UNSET:
            field_dict["international_order_type"] = international_order_type
        if currency is not UNSET:
            field_dict["currency"] = currency
        if terms_of_invoice is not UNSET:
            field_dict["Terms_Of_Invoice"] = terms_of_invoice
        if igst_payment_status is not UNSET:
            field_dict["igstPaymentStatus"] = igst_payment_status
        if payment_transaction_id is not UNSET:
            field_dict["payment_transaction_id"] = payment_transaction_id
        if website_url is not UNSET:
            field_dict["website_url"] = website_url
        if channel_invoice_no is not UNSET:
            field_dict["channel_invoice_no"] = channel_invoice_no
        if channel_invoice_date is not UNSET:
            field_dict["channel_invoice_date"] = channel_invoice_date
        if franchise_seller_id is not UNSET:
            field_dict["franchise_seller_id"] = franchise_seller_id
        if franchisee_seller is not UNSET:
            field_dict["franchisee_seller"] = franchisee_seller
        if skip_dimensions is not UNSET:
            field_dict["skip_dimensions"] = skip_dimensions
        if skip_weight is not UNSET:
            field_dict["skip_weight"] = skip_weight
        if box_name is not UNSET:
            field_dict["box_name"] = box_name
        if is_order_revamp is not UNSET:
            field_dict["is_order_revamp"] = is_order_revamp
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if quick_pickup_address_id is not UNSET:
            field_dict["quick_pickup_address_id"] = quick_pickup_address_id
        if quick_delivery_address_ids is not UNSET:
            field_dict["quick_delivery_address_ids"] = quick_delivery_address_ids
        if quick_delivery_pickup_address_id is not UNSET:
            field_dict["quick_delivery_pickup_address_id"] = quick_delivery_pickup_address_id
        if quick_pickup_address_type is not UNSET:
            field_dict["quick_pickup_address_type"] = quick_pickup_address_type
        if quick_delivery_address_type is not UNSET:
            field_dict["quick_delivery_address_type"] = quick_delivery_address_type
        if quick_drop_addresses is not UNSET:
            field_dict["quick_drop_addresses"] = quick_drop_addresses
        if pickup_otp is not UNSET:
            field_dict["pickup_otp"] = pickup_otp
        if surge_fees is not UNSET:
            field_dict["surge_fees"] = surge_fees
        if search_rider_for is not UNSET:
            field_dict["search_rider_for"] = search_rider_for
        if collect_shipping_fees is not UNSET:
            field_dict["collect_shipping_fees"] = collect_shipping_fees
        if ewaybill_no is not UNSET:
            field_dict["ewaybill_no"] = ewaybill_no
        if reference_purchase_id is not UNSET:
            field_dict["reference_purchase_id"] = reference_purchase_id
        if courier_category_id is not UNSET:
            field_dict["courier_category_id"] = courier_category_id
        if payload_category is not UNSET:
            field_dict["payload_category"] = payload_category
        if product_category is not UNSET:
            field_dict["product_category"] = product_category
        if comment is not UNSET:
            field_dict["comment"] = comment
        if reseller_name is not UNSET:
            field_dict["reseller_name"] = reseller_name
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if billing_isd_code is not UNSET:
            field_dict["billing_isd_code"] = billing_isd_code
        if customer_gstin is not UNSET:
            field_dict["customer_gstin"] = customer_gstin
        if invoice_number is not UNSET:
            field_dict["invoice_number"] = invoice_number
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if cod_charges is not UNSET:
            field_dict["cod_charges"] = cod_charges
        if seller_cod_charge is not UNSET:
            field_dict["seller_cod_charge"] = seller_cod_charge
        if invoice_date is not UNSET:
            field_dict["invoice_date"] = invoice_date
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if shipping_mode is not UNSET:
            field_dict["shipping_mode"] = shipping_mode
        if personal_order is not UNSET:
            field_dict["personal_order"] = personal_order
        if custom_order_id is not UNSET:
            field_dict["custom_order_id"] = custom_order_id
        if app_order_id is not UNSET:
            field_dict["app_order_id"] = app_order_id
        if package_instructions is not UNSET:
            field_dict["package_instructions"] = package_instructions
        if channel_invoice_url is not UNSET:
            field_dict["channel_invoice_url"] = channel_invoice_url
        if lang is not UNSET:
            field_dict["lang"] = lang
        if verbose is not UNSET:
            field_dict["verbose"] = verbose
        if what3words_address is not UNSET:
            field_dict["what3words_address"] = what3words_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_order_body_franchisee_seller import CreateOrderBodyFranchiseeSeller # noqa: PLC0415
        from ..models.create_order_body_pickup_address import CreateOrderBodyPickupAddress # noqa: PLC0415
        from ..models.create_order_body_quick_drop_addresses_item import CreateOrderBodyQuickDropAddressesItem # noqa: PLC0415
        from ..models.order_item import OrderItem # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = d.pop("order_date")

        pickup_location = d.pop("pickup_location")

        payment_method = d.pop("payment_method")

        sub_total = d.pop("sub_total")

        shipping_is_billing = d.pop("shipping_is_billing")

        billing_customer_name = d.pop("billing_customer_name")

        billing_last_name = d.pop("billing_last_name")

        billing_email = d.pop("billing_email")

        billing_address = d.pop("billing_address")

        billing_city = d.pop("billing_city")

        billing_state = d.pop("billing_state")

        billing_country = d.pop("billing_country")

        billing_pincode = d.pop("billing_pincode")

        billing_phone = d.pop("billing_phone")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        weight = d.pop("weight")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = OrderItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        pickup_code = d.pop("pickup_code", UNSET)

        pickup_location_id = d.pop("pickup_location_id", UNSET)

        _pickup_address = d.pop("pickup_address", UNSET)
        pickup_address: CreateOrderBodyPickupAddress | Unset
        if isinstance(_pickup_address,  Unset):
            pickup_address = UNSET
        else:
            pickup_address = CreateOrderBodyPickupAddress.from_dict(_pickup_address)




        channel_id = d.pop("channel_id", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        partial_cod_collected = d.pop("partial_cod_collected", UNSET)

        is_document = d.pop("is_document", UNSET)

        invoice_url = d.pop("invoice_url", UNSET)

        order_tag = d.pop("order_tag", UNSET)

        shipping_plan = d.pop("shippingPlan", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        package_count = d.pop("package_count", UNSET)

        billing_address_2 = d.pop("billing_address_2", UNSET)

        billing_alternate_phone = d.pop("billing_alternate_phone", UNSET)

        shipping_customer_name = d.pop("shipping_customer_name", UNSET)

        shipping_last_name = d.pop("shipping_last_name", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        shipping_address = d.pop("shipping_address", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_city = d.pop("shipping_city", UNSET)

        shipping_state = d.pop("shipping_state", UNSET)

        shipping_country = d.pop("shipping_country", UNSET)

        shipping_pincode = d.pop("shipping_pincode", UNSET)

        shipping_phone = d.pop("shipping_phone", UNSET)

        shipping_country_iso = d.pop("shipping_country_iso", UNSET)

        billing_country_iso = d.pop("billing_country_iso", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        def _parse_purpose_of_shipment(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        purpose_of_shipment = _parse_purpose_of_shipment(d.pop("purpose_of_shipment", UNSET))


        international_order_type = d.pop("international_order_type", UNSET)

        currency = d.pop("currency", UNSET)

        _terms_of_invoice = d.pop("Terms_Of_Invoice", UNSET)
        terms_of_invoice: CreateOrderBodyTermsOfInvoice | Unset
        if isinstance(_terms_of_invoice,  Unset):
            terms_of_invoice = UNSET
        else:
            terms_of_invoice = check_create_order_body_terms_of_invoice(_terms_of_invoice)




        igst_payment_status = d.pop("igstPaymentStatus", UNSET)

        payment_transaction_id = d.pop("payment_transaction_id", UNSET)

        website_url = d.pop("website_url", UNSET)

        channel_invoice_no = d.pop("channel_invoice_no", UNSET)

        _channel_invoice_date = d.pop("channel_invoice_date", UNSET)
        channel_invoice_date: datetime.date | Unset
        if isinstance(_channel_invoice_date,  Unset):
            channel_invoice_date = UNSET
        else:
            channel_invoice_date = datetime.date.fromisoformat(_channel_invoice_date)




        franchise_seller_id = d.pop("franchise_seller_id", UNSET)

        _franchisee_seller = d.pop("franchisee_seller", UNSET)
        franchisee_seller: CreateOrderBodyFranchiseeSeller | Unset
        if isinstance(_franchisee_seller,  Unset):
            franchisee_seller = UNSET
        else:
            franchisee_seller = CreateOrderBodyFranchiseeSeller.from_dict(_franchisee_seller)




        skip_dimensions = d.pop("skip_dimensions", UNSET)

        skip_weight = d.pop("skip_weight", UNSET)

        box_name = d.pop("box_name", UNSET)

        is_order_revamp = d.pop("is_order_revamp", UNSET)

        is_insurance_opt = d.pop("is_insurance_opt", UNSET)

        quick_pickup_address_id = d.pop("quick_pickup_address_id", UNSET)

        quick_delivery_address_ids = cast(list[str], d.pop("quick_delivery_address_ids", UNSET))


        quick_delivery_pickup_address_id = d.pop("quick_delivery_pickup_address_id", UNSET)

        quick_pickup_address_type = d.pop("quick_pickup_address_type", UNSET)

        quick_delivery_address_type = d.pop("quick_delivery_address_type", UNSET)

        _quick_drop_addresses = d.pop("quick_drop_addresses", UNSET)
        quick_drop_addresses: list[CreateOrderBodyQuickDropAddressesItem] | Unset = UNSET
        if _quick_drop_addresses is not UNSET:
            quick_drop_addresses = []
            for quick_drop_addresses_item_data in _quick_drop_addresses:
                quick_drop_addresses_item = CreateOrderBodyQuickDropAddressesItem.from_dict(quick_drop_addresses_item_data)



                quick_drop_addresses.append(quick_drop_addresses_item)


        pickup_otp = d.pop("pickup_otp", UNSET)

        surge_fees = d.pop("surge_fees", UNSET)

        search_rider_for = d.pop("search_rider_for", UNSET)

        collect_shipping_fees = d.pop("collect_shipping_fees", UNSET)

        ewaybill_no = d.pop("ewaybill_no", UNSET)

        reference_purchase_id = d.pop("reference_purchase_id", UNSET)

        courier_category_id = d.pop("courier_category_id", UNSET)

        payload_category = d.pop("payload_category", UNSET)

        product_category = d.pop("product_category", UNSET)

        comment = d.pop("comment", UNSET)

        reseller_name = d.pop("reseller_name", UNSET)

        company_name = d.pop("company_name", UNSET)

        billing_isd_code = d.pop("billing_isd_code", UNSET)

        customer_gstin = d.pop("customer_gstin", UNSET)

        invoice_number = d.pop("invoice_number", UNSET)

        _order_type = d.pop("order_type", UNSET)
        order_type: CreateOrderBodyOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_create_order_body_order_type(_order_type)




        cod_charges = d.pop("cod_charges", UNSET)

        seller_cod_charge = d.pop("seller_cod_charge", UNSET)

        _invoice_date = d.pop("invoice_date", UNSET)
        invoice_date: datetime.date | Unset
        if isinstance(_invoice_date,  Unset):
            invoice_date = UNSET
        else:
            invoice_date = datetime.date.fromisoformat(_invoice_date)




        isd_code = d.pop("isd_code", UNSET)

        _shipping_mode = d.pop("shipping_mode", UNSET)
        shipping_mode: CreateOrderBodyShippingMode | Unset
        if isinstance(_shipping_mode,  Unset):
            shipping_mode = UNSET
        else:
            shipping_mode = check_create_order_body_shipping_mode(_shipping_mode)




        personal_order = d.pop("personal_order", UNSET)

        custom_order_id = d.pop("custom_order_id", UNSET)

        app_order_id = d.pop("app_order_id", UNSET)

        package_instructions = d.pop("package_instructions", UNSET)

        channel_invoice_url = d.pop("channel_invoice_url", UNSET)

        _lang = d.pop("lang", UNSET)
        lang: CreateOrderBodyLang | Unset
        if isinstance(_lang,  Unset):
            lang = UNSET
        else:
            lang = check_create_order_body_lang(_lang)




        verbose = d.pop("verbose", UNSET)

        what3words_address = d.pop("what3words_address", UNSET)

        create_order_body = cls(
            order_id=order_id,
            order_date=order_date,
            pickup_location=pickup_location,
            payment_method=payment_method,
            sub_total=sub_total,
            shipping_is_billing=shipping_is_billing,
            billing_customer_name=billing_customer_name,
            billing_last_name=billing_last_name,
            billing_email=billing_email,
            billing_address=billing_address,
            billing_city=billing_city,
            billing_state=billing_state,
            billing_country=billing_country,
            billing_pincode=billing_pincode,
            billing_phone=billing_phone,
            length=length,
            breadth=breadth,
            height=height,
            weight=weight,
            order_items=order_items,
            pickup_code=pickup_code,
            pickup_location_id=pickup_location_id,
            pickup_address=pickup_address,
            channel_id=channel_id,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            transaction_charges=transaction_charges,
            total_discount=total_discount,
            partial_cod_collected=partial_cod_collected,
            is_document=is_document,
            invoice_url=invoice_url,
            order_tag=order_tag,
            shipping_plan=shipping_plan,
            shipping_method=shipping_method,
            package_count=package_count,
            billing_address_2=billing_address_2,
            billing_alternate_phone=billing_alternate_phone,
            shipping_customer_name=shipping_customer_name,
            shipping_last_name=shipping_last_name,
            shipping_email=shipping_email,
            shipping_address=shipping_address,
            shipping_address_2=shipping_address_2,
            shipping_city=shipping_city,
            shipping_state=shipping_state,
            shipping_country=shipping_country,
            shipping_pincode=shipping_pincode,
            shipping_phone=shipping_phone,
            shipping_country_iso=shipping_country_iso,
            billing_country_iso=billing_country_iso,
            latitude=latitude,
            longitude=longitude,
            purpose_of_shipment=purpose_of_shipment,
            international_order_type=international_order_type,
            currency=currency,
            terms_of_invoice=terms_of_invoice,
            igst_payment_status=igst_payment_status,
            payment_transaction_id=payment_transaction_id,
            website_url=website_url,
            channel_invoice_no=channel_invoice_no,
            channel_invoice_date=channel_invoice_date,
            franchise_seller_id=franchise_seller_id,
            franchisee_seller=franchisee_seller,
            skip_dimensions=skip_dimensions,
            skip_weight=skip_weight,
            box_name=box_name,
            is_order_revamp=is_order_revamp,
            is_insurance_opt=is_insurance_opt,
            quick_pickup_address_id=quick_pickup_address_id,
            quick_delivery_address_ids=quick_delivery_address_ids,
            quick_delivery_pickup_address_id=quick_delivery_pickup_address_id,
            quick_pickup_address_type=quick_pickup_address_type,
            quick_delivery_address_type=quick_delivery_address_type,
            quick_drop_addresses=quick_drop_addresses,
            pickup_otp=pickup_otp,
            surge_fees=surge_fees,
            search_rider_for=search_rider_for,
            collect_shipping_fees=collect_shipping_fees,
            ewaybill_no=ewaybill_no,
            reference_purchase_id=reference_purchase_id,
            courier_category_id=courier_category_id,
            payload_category=payload_category,
            product_category=product_category,
            comment=comment,
            reseller_name=reseller_name,
            company_name=company_name,
            billing_isd_code=billing_isd_code,
            customer_gstin=customer_gstin,
            invoice_number=invoice_number,
            order_type=order_type,
            cod_charges=cod_charges,
            seller_cod_charge=seller_cod_charge,
            invoice_date=invoice_date,
            isd_code=isd_code,
            shipping_mode=shipping_mode,
            personal_order=personal_order,
            custom_order_id=custom_order_id,
            app_order_id=app_order_id,
            package_instructions=package_instructions,
            channel_invoice_url=channel_invoice_url,
            lang=lang,
            verbose=verbose,
            what3words_address=what3words_address,
        )


        create_order_body.additional_properties = d
        return create_order_body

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
