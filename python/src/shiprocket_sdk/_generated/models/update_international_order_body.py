from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_international_order_body_order_type import check_update_international_order_body_order_type
from ..models.update_international_order_body_order_type import UpdateInternationalOrderBodyOrderType
from ..models.update_international_order_body_purpose_of_shipment import check_update_international_order_body_purpose_of_shipment
from ..models.update_international_order_body_purpose_of_shipment import UpdateInternationalOrderBodyPurposeOfShipment
from ..models.update_international_order_body_terms_of_invoice import check_update_international_order_body_terms_of_invoice
from ..models.update_international_order_body_terms_of_invoice import UpdateInternationalOrderBodyTermsOfInvoice
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.update_international_order_body_order_items_item import UpdateInternationalOrderBodyOrderItemsItem





T = TypeVar("T", bound="UpdateInternationalOrderBody")



@_attrs_define
class UpdateInternationalOrderBody:
    """ 
        Attributes:
            order_id (str): Your order id. On this endpoint it does not have to be unique: the uniqueness check applied on
                other routes is not applied to API requests.
            order_date (datetime.date): Order placement date. Required; a date within the last 6 months.
            shipping_is_billing (bool): Required; 1 or 0. 1 when the shipping address doubles as the billing address. When
                is_order_revamp is 1, 0 makes the billing_* fields mandatory; by default it makes the shipping_* fields
                mandatory for India destinations.
            order_items (list[UpdateInternationalOrderBodyOrderItemsItem]): Line items of the order; `required`. Rules are
                cleared entirely when shipping_method is B2B (boxes.*.innerDetails is used instead).
            payment_method (str): Payment mode. Required; for an international shipping_country anything other than
                'prepaid' (case-insensitive) is rejected. Whether the value is applied to the order may depend on your account
                settings.
            sub_total (float): Order sub total. Required, numeric. Requests with a sub total of 0 or less, or a grand total
                of 0 or less, are rejected for international destinations (and a grand total of 0 or less for COD). Not used
                when shipping_method is B2B.
            weight (float): Shipment weight in kg. Required, more than 0 and at most 10000. With skip_weight sent and true
                it becomes optional; sent and false it stays required with no upper limit. Not used for B2B and marine FCL
                orders.
            length (float): Package length in cm. Required, at least 0.5; when skip_dimensions is set it becomes optional
                (any positive number). Not used for B2B and marine orders. Requests where two of length, breadth and height
                equal 1 are also rejected.
            breadth (float): Package breadth in cm; same rule set as length.
            height (float): Package height in cm; same rule set as length.
            currency (str): The currency of the order. Possible values are INR, USD, GBP, EUR, AUD, CAD, SAR, AED, SGD.
            isd_code (str | Unset):
            billing_isd_code (str | Unset):
            channel_id (int | Unset): Custom channel id used to scope the channel lookup (only applied when > 0).
            billing_customer_name (str | Unset): Billing first name. Required by default.
            billing_last_name (str | Unset):
            billing_address (str | Unset): Billing address line 1. Required (when is_order_revamp is 1, required only when
                shipping_is_billing is 0). 1 to 190 characters.
            billing_address_2 (str | Unset): Billing address line 2; `max:<combined_address_max_character_limit>` (190
                default).
            billing_city (str | Unset): Billing city, at most 40 characters. When is_order_revamp is 1 it is required only
                when shipping_is_billing is 0.
            billing_state (str | Unset): Billing state. Required by default; when is_order_revamp is 1 it is required only
                when shipping_is_billing is 0 and billing_country is India.
            billing_country (str | Unset): Billing country. Required (when is_order_revamp is 1, required only when
                shipping_is_billing is 0). It decides which billing phone and pincode rules apply.
            billing_pincode (str | Unset): Billing postal code. Always required by default: when billing_country is exactly
                'India' it must be a 6-digit number of at least 100000, otherwise at most 20 characters. When is_order_revamp is
                1 it is only enforced when shipping_is_billing is 0, and then only if the billing country requires a postcode.
            billing_email (str | Unset): Billing email; must be a valid email when sent.
            billing_phone (str | Unset): Billing phone. Required and numeric; for India it must be exactly 10 digits. When
                is_order_revamp is 1 it is only enforced when shipping_is_billing is 0.
            landmark (str | Unset):
            shipping_customer_name (str | Unset): Consignee first name. Required when is_order_revamp is 1; by default
                required for India destinations when shipping_is_billing is 0. For CargoX international_order_type orders it is
                limited to 35 characters.
            shipping_last_name (str | Unset): Consignee last name. When is_order_revamp is 1 the key must be sent (the value
                may be empty).
            shipping_address (str | Unset): Consignee address line 1. When is_order_revamp is 1 it is required, 1 to 190
                characters. The combined length of shipping_address and shipping_address_2 must be 3 to 190 characters.
            shipping_address_2 (str | Unset): Consignee address line 2; `max:<combined_address_max_character_limit>` (190
                default).
            shipping_city (str | Unset): Consignee city, at most 40 characters. Required when is_order_revamp is 1; by
                default required for India destinations when shipping_is_billing is 0.
            order_type (UpdateInternationalOrderBodyOrderType | Unset): Order classification. When shipping_method is not
                'SL' and order_type is non-empty, it must be one of ESSENTIALS, NON ESSENTIALS, 1 or 0 (case-insensitive);
                anything else answers 400.
            shipping_country (str | Unset): Destination country. An international shipping_country switches on the entire
                international rule set; required when is_order_revamp is 1.
            shipping_pincode (str | Unset): Consignee postal code. For India: required, a 6-digit number of at least 100000.
            shipping_state (str | Unset): Consignee state. Required for India destinations when is_order_revamp is 1; by
                default required for India destinations when shipping_is_billing is 0.
            shipping_email (str | Unset): Consignee email. Must be a valid email when sent; by default required for India
                destinations when shipping_is_billing is 0.
            product_category (str | Unset):
            shipping_phone (str | Unset): Consignee phone. Required and numeric when shipping_is_billing is 0; for India it
                must be exactly 10 digits.
            billing_alternate_phone (str | Unset): Alternate billing phone. Numeric; 10 digits for India, any length for
                other billing or shipping countries.
            shipping_charges (float | Unset): Shipping charges; `nullable`.
            giftwrap_charges (float | Unset): Gift wrap charges; optional, numeric.
            transaction_charges (float | Unset): Transaction charges; optional, numeric.
            total_discount (float | Unset): Total discount; optional, numeric. The grand total is sub_total + giftwrap +
                shipping + transaction charges - total_discount.
            pickup_location_id (float | Unset): Numeric pickup location id; `numeric`.
            reseller_name (str | Unset):
            company_name (str | Unset): Consignee company name; required for B2B orders, at most 255 characters.
            ewaybill_no (str | Unset):
            customer_gstin (str | Unset): Consignee GSTIN; required for B2B orders, at most 255 characters.
            is_order_revamp (bool | Unset): Selects the newer validation rules when strictly equal to 1: the shipping_*
                fields become mandatory and the billing_* fields are required only when shipping_is_billing is 0. Any other
                value (including absence) uses the default rules, where billing_customer_name, billing_last_name,
                billing_address, billing_state, billing_country, billing_phone and billing_pincode are all mandatory.
            is_document (bool | Unset):
            delivery_challan (bool | Unset):
            order_tag (str | Unset):
            purpose_of_shipment (UpdateInternationalOrderBodyPurposeOfShipment | Unset): The purpose of the shipment: 0 -
                gift, 1 - sample, 2 - commercial, 3 - cargo. Commercial makes the item HSN codes mandatory.
            reason_of_export (int | Unset): The reason for the export. Possible values are 0 - BONAFIDE_SAMPLE, 1 - SAMPLE,
                2 - GIFT, 3 - COMMERCIAL. Not used by the API at present.
            terms_of_invoice (UpdateInternationalOrderBodyTermsOfInvoice | Unset): The term of invoice: FOB, CIF, DDP or DDU
                (any case). Defaults to CIF.
            is_insurance_opt (bool | Unset): Send true to opt the shipment in to shipment insurance. May depend on your
                account settings.
            pickup_location (str | Unset): Pickup location identifier; `string`.
            skip_dimensions (bool | Unset): When present and truthy, length/breadth/height only need to be positive numbers
                (they are no longer required and the 0.5 minimum is dropped).
            skip_weight (bool | Unset): When sent and true, weight becomes optional (any positive number). When sent and
                false, weight is required and must be more than 0, with no upper limit.
            shipping_method (str | Unset): Shipping method. 'SL' skips the order_type check. 'HL' (hyperlocal) activates a
                separate hyperlocal rule set.
            international_order_type (int | Unset): International order type.
            payment_transaction_id (str | Unset): Payment transaction reference. For international orders only: if either
                this or website_url is non-empty, both become required (1 to 10 characters here).
            website_url (str | Unset): Seller website URL. For international orders only: if either this or
                payment_transaction_id is non-empty, both become required (5 to 50 characters here).
            channel_invoice_no (str | Unset): Seller invoice number. For a non-India shipping_country it is optional, at
                most 30 characters, letters, digits, `/`, `(`, `)` and `-` only, and must be unique on your account. For India
                it is simply optional.
            channel_invoice_date (datetime.date | Unset): Invoice date. For non-India destinations it must be a date within
                the last year and not after today; optional.
            channel_invoice_url (str | Unset): Hosted invoice URL applied to the order; no validation rule.
            franchise_seller_id (str | Unset): Franchise seller id; for a shipping country other than India it must be a
                franchise seller of your account (null, 0 and '0' are ignored).
            package (str | Unset): Failures are swallowed and logged.
            package_count (int | Unset): Number of packages. The 2-to-20 limit applies only to domestic orders, so it does
                not apply on this international route.
            lang (str | Unset):
            payload_category (str | Unset): Payload category for ONDC vendor orders; `string`.
            reference_purchase_id (str | Unset): Etsy reference purchase id; `string`, only added for Etsy vendor-code
                callers.
            verbose (bool | Unset):
            commodity (bool | Unset): Indicates if the order is a commodity or not: true/yes/1 stores true, anything else
                false.
            mies (bool | Unset): MIES flag of an international order. Applied on update: `true` (or `yes`) is stored as
                true, any other value as false.
     """

    order_id: str
    order_date: datetime.date
    shipping_is_billing: bool
    order_items: list[UpdateInternationalOrderBodyOrderItemsItem]
    payment_method: str
    sub_total: float
    weight: float
    length: float
    breadth: float
    height: float
    currency: str
    isd_code: str | Unset = UNSET
    billing_isd_code: str | Unset = UNSET
    channel_id: int | Unset = UNSET
    billing_customer_name: str | Unset = UNSET
    billing_last_name: str | Unset = UNSET
    billing_address: str | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    billing_city: str | Unset = UNSET
    billing_state: str | Unset = UNSET
    billing_country: str | Unset = UNSET
    billing_pincode: str | Unset = UNSET
    billing_email: str | Unset = UNSET
    billing_phone: str | Unset = UNSET
    landmark: str | Unset = UNSET
    shipping_customer_name: str | Unset = UNSET
    shipping_last_name: str | Unset = UNSET
    shipping_address: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_city: str | Unset = UNSET
    order_type: UpdateInternationalOrderBodyOrderType | Unset = UNSET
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
    is_order_revamp: bool | Unset = UNSET
    is_document: bool | Unset = UNSET
    delivery_challan: bool | Unset = UNSET
    order_tag: str | Unset = UNSET
    purpose_of_shipment: UpdateInternationalOrderBodyPurposeOfShipment | Unset = UNSET
    reason_of_export: int | Unset = UNSET
    terms_of_invoice: UpdateInternationalOrderBodyTermsOfInvoice | Unset = UNSET
    is_insurance_opt: bool | Unset = UNSET
    pickup_location: str | Unset = UNSET
    skip_dimensions: bool | Unset = UNSET
    skip_weight: bool | Unset = UNSET
    shipping_method: str | Unset = UNSET
    international_order_type: int | Unset = UNSET
    payment_transaction_id: str | Unset = UNSET
    website_url: str | Unset = UNSET
    channel_invoice_no: str | Unset = UNSET
    channel_invoice_date: datetime.date | Unset = UNSET
    channel_invoice_url: str | Unset = UNSET
    franchise_seller_id: str | Unset = UNSET
    package: str | Unset = UNSET
    package_count: int | Unset = UNSET
    lang: str | Unset = UNSET
    payload_category: str | Unset = UNSET
    reference_purchase_id: str | Unset = UNSET
    verbose: bool | Unset = UNSET
    commodity: bool | Unset = UNSET
    mies: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_international_order_body_order_items_item import UpdateInternationalOrderBodyOrderItemsItem # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date.isoformat()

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

        isd_code = self.isd_code

        billing_isd_code = self.billing_isd_code

        channel_id = self.channel_id

        billing_customer_name = self.billing_customer_name

        billing_last_name = self.billing_last_name

        billing_address = self.billing_address

        billing_address_2 = self.billing_address_2

        billing_city = self.billing_city

        billing_state = self.billing_state

        billing_country = self.billing_country

        billing_pincode = self.billing_pincode

        billing_email = self.billing_email

        billing_phone = self.billing_phone

        landmark = self.landmark

        shipping_customer_name = self.shipping_customer_name

        shipping_last_name = self.shipping_last_name

        shipping_address = self.shipping_address

        shipping_address_2 = self.shipping_address_2

        shipping_city = self.shipping_city

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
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

        terms_of_invoice: str | Unset = UNSET
        if not isinstance(self.terms_of_invoice, Unset):
            terms_of_invoice = self.terms_of_invoice


        is_insurance_opt = self.is_insurance_opt

        pickup_location = self.pickup_location

        skip_dimensions = self.skip_dimensions

        skip_weight = self.skip_weight

        shipping_method = self.shipping_method

        international_order_type = self.international_order_type

        payment_transaction_id = self.payment_transaction_id

        website_url = self.website_url

        channel_invoice_no = self.channel_invoice_no

        channel_invoice_date: str | Unset = UNSET
        if not isinstance(self.channel_invoice_date, Unset):
            channel_invoice_date = self.channel_invoice_date.isoformat()

        channel_invoice_url = self.channel_invoice_url

        franchise_seller_id = self.franchise_seller_id

        package = self.package

        package_count = self.package_count

        lang = self.lang

        payload_category = self.payload_category

        reference_purchase_id = self.reference_purchase_id

        verbose = self.verbose

        commodity = self.commodity

        mies = self.mies


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_date": order_date,
            "shipping_is_billing": shipping_is_billing,
            "order_items": order_items,
            "payment_method": payment_method,
            "sub_total": sub_total,
            "weight": weight,
            "length": length,
            "breadth": breadth,
            "height": height,
            "currency": currency,
        })
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if billing_isd_code is not UNSET:
            field_dict["billing_isd_code"] = billing_isd_code
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if billing_customer_name is not UNSET:
            field_dict["billing_customer_name"] = billing_customer_name
        if billing_last_name is not UNSET:
            field_dict["billing_last_name"] = billing_last_name
        if billing_address is not UNSET:
            field_dict["billing_address"] = billing_address
        if billing_address_2 is not UNSET:
            field_dict["billing_address_2"] = billing_address_2
        if billing_city is not UNSET:
            field_dict["billing_city"] = billing_city
        if billing_state is not UNSET:
            field_dict["billing_state"] = billing_state
        if billing_country is not UNSET:
            field_dict["billing_country"] = billing_country
        if billing_pincode is not UNSET:
            field_dict["billing_pincode"] = billing_pincode
        if billing_email is not UNSET:
            field_dict["billing_email"] = billing_email
        if billing_phone is not UNSET:
            field_dict["billing_phone"] = billing_phone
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
        if terms_of_invoice is not UNSET:
            field_dict["Terms_Of_Invoice"] = terms_of_invoice
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if skip_dimensions is not UNSET:
            field_dict["skip_dimensions"] = skip_dimensions
        if skip_weight is not UNSET:
            field_dict["skip_weight"] = skip_weight
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if international_order_type is not UNSET:
            field_dict["international_order_type"] = international_order_type
        if payment_transaction_id is not UNSET:
            field_dict["payment_transaction_id"] = payment_transaction_id
        if website_url is not UNSET:
            field_dict["website_url"] = website_url
        if channel_invoice_no is not UNSET:
            field_dict["channel_invoice_no"] = channel_invoice_no
        if channel_invoice_date is not UNSET:
            field_dict["channel_invoice_date"] = channel_invoice_date
        if channel_invoice_url is not UNSET:
            field_dict["channel_invoice_url"] = channel_invoice_url
        if franchise_seller_id is not UNSET:
            field_dict["franchise_seller_id"] = franchise_seller_id
        if package is not UNSET:
            field_dict["package"] = package
        if package_count is not UNSET:
            field_dict["package_count"] = package_count
        if lang is not UNSET:
            field_dict["lang"] = lang
        if payload_category is not UNSET:
            field_dict["payload_category"] = payload_category
        if reference_purchase_id is not UNSET:
            field_dict["reference_purchase_id"] = reference_purchase_id
        if verbose is not UNSET:
            field_dict["verbose"] = verbose
        if commodity is not UNSET:
            field_dict["commodity"] = commodity
        if mies is not UNSET:
            field_dict["mies"] = mies

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_international_order_body_order_items_item import UpdateInternationalOrderBodyOrderItemsItem # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = datetime.date.fromisoformat(d.pop("order_date"))




        shipping_is_billing = d.pop("shipping_is_billing")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = UpdateInternationalOrderBodyOrderItemsItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        payment_method = d.pop("payment_method")

        sub_total = d.pop("sub_total")

        weight = d.pop("weight")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        currency = d.pop("currency")

        isd_code = d.pop("isd_code", UNSET)

        billing_isd_code = d.pop("billing_isd_code", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        billing_customer_name = d.pop("billing_customer_name", UNSET)

        billing_last_name = d.pop("billing_last_name", UNSET)

        billing_address = d.pop("billing_address", UNSET)

        billing_address_2 = d.pop("billing_address_2", UNSET)

        billing_city = d.pop("billing_city", UNSET)

        billing_state = d.pop("billing_state", UNSET)

        billing_country = d.pop("billing_country", UNSET)

        billing_pincode = d.pop("billing_pincode", UNSET)

        billing_email = d.pop("billing_email", UNSET)

        billing_phone = d.pop("billing_phone", UNSET)

        landmark = d.pop("landmark", UNSET)

        shipping_customer_name = d.pop("shipping_customer_name", UNSET)

        shipping_last_name = d.pop("shipping_last_name", UNSET)

        shipping_address = d.pop("shipping_address", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_city = d.pop("shipping_city", UNSET)

        _order_type = d.pop("order_type", UNSET)
        order_type: UpdateInternationalOrderBodyOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_update_international_order_body_order_type(_order_type)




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
        purpose_of_shipment: UpdateInternationalOrderBodyPurposeOfShipment | Unset
        if isinstance(_purpose_of_shipment,  Unset):
            purpose_of_shipment = UNSET
        else:
            purpose_of_shipment = check_update_international_order_body_purpose_of_shipment(_purpose_of_shipment)




        reason_of_export = d.pop("reasonOfExport", UNSET)

        _terms_of_invoice = d.pop("Terms_Of_Invoice", UNSET)
        terms_of_invoice: UpdateInternationalOrderBodyTermsOfInvoice | Unset
        if isinstance(_terms_of_invoice,  Unset):
            terms_of_invoice = UNSET
        else:
            terms_of_invoice = check_update_international_order_body_terms_of_invoice(_terms_of_invoice)




        is_insurance_opt = d.pop("is_insurance_opt", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        skip_dimensions = d.pop("skip_dimensions", UNSET)

        skip_weight = d.pop("skip_weight", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        international_order_type = d.pop("international_order_type", UNSET)

        payment_transaction_id = d.pop("payment_transaction_id", UNSET)

        website_url = d.pop("website_url", UNSET)

        channel_invoice_no = d.pop("channel_invoice_no", UNSET)

        _channel_invoice_date = d.pop("channel_invoice_date", UNSET)
        channel_invoice_date: datetime.date | Unset
        if isinstance(_channel_invoice_date,  Unset):
            channel_invoice_date = UNSET
        else:
            channel_invoice_date = datetime.date.fromisoformat(_channel_invoice_date)




        channel_invoice_url = d.pop("channel_invoice_url", UNSET)

        franchise_seller_id = d.pop("franchise_seller_id", UNSET)

        package = d.pop("package", UNSET)

        package_count = d.pop("package_count", UNSET)

        lang = d.pop("lang", UNSET)

        payload_category = d.pop("payload_category", UNSET)

        reference_purchase_id = d.pop("reference_purchase_id", UNSET)

        verbose = d.pop("verbose", UNSET)

        commodity = d.pop("commodity", UNSET)

        mies = d.pop("mies", UNSET)

        update_international_order_body = cls(
            order_id=order_id,
            order_date=order_date,
            shipping_is_billing=shipping_is_billing,
            order_items=order_items,
            payment_method=payment_method,
            sub_total=sub_total,
            weight=weight,
            length=length,
            breadth=breadth,
            height=height,
            currency=currency,
            isd_code=isd_code,
            billing_isd_code=billing_isd_code,
            channel_id=channel_id,
            billing_customer_name=billing_customer_name,
            billing_last_name=billing_last_name,
            billing_address=billing_address,
            billing_address_2=billing_address_2,
            billing_city=billing_city,
            billing_state=billing_state,
            billing_country=billing_country,
            billing_pincode=billing_pincode,
            billing_email=billing_email,
            billing_phone=billing_phone,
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
            terms_of_invoice=terms_of_invoice,
            is_insurance_opt=is_insurance_opt,
            pickup_location=pickup_location,
            skip_dimensions=skip_dimensions,
            skip_weight=skip_weight,
            shipping_method=shipping_method,
            international_order_type=international_order_type,
            payment_transaction_id=payment_transaction_id,
            website_url=website_url,
            channel_invoice_no=channel_invoice_no,
            channel_invoice_date=channel_invoice_date,
            channel_invoice_url=channel_invoice_url,
            franchise_seller_id=franchise_seller_id,
            package=package,
            package_count=package_count,
            lang=lang,
            payload_category=payload_category,
            reference_purchase_id=reference_purchase_id,
            verbose=verbose,
            commodity=commodity,
            mies=mies,
        )


        update_international_order_body.additional_properties = d
        return update_international_order_body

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
