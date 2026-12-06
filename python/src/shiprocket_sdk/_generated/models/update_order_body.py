from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_order_body_is_order_revamp import check_update_order_body_is_order_revamp
from ..models.update_order_body_is_order_revamp import UpdateOrderBodyIsOrderRevamp
from ..models.update_order_body_order_type import check_update_order_body_order_type
from ..models.update_order_body_order_type import UpdateOrderBodyOrderType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_order_body_order_items_item import UpdateOrderBodyOrderItemsItem





T = TypeVar("T", bound="UpdateOrderBody")



@_attrs_define
class UpdateOrderBody:
    """ 
        Attributes:
            order_id (str): Channel order id of the existing custom order to update. It may not start with ?, ! or = and may
                not contain + \\, * % ^. Max 50 characters. Uniqueness is not checked on this operation.
            order_date (str): Order date; must be strictly after the date six months before today (validation only, not
                applied on update).
            billing_customer_name (str): Billing customer first name (HTML not allowed when is_order_revamp is 1). Required
                unless is_order_revamp is 1 and shipping_is_billing is not 0.
            billing_last_name (str): Billing customer last name. Must be present (may be empty) when is_order_revamp is not
                1; optional string otherwise.
            billing_address (str): Billing address line 1; combined with billing_address_2 it must be 3 to 190 characters.
            billing_pincode (str): Billing postal code. Non-revamp: required; 6 digits numeric >= 100000 when
                billing_country is India, otherwise max 20 chars. Revamp with shipping_is_billing=0: same rules per
                billing_country.
            billing_state (str): Billing state; required when is_order_revamp is not 1, or when is_order_revamp=1,
                shipping_is_billing=0 and billing_country is India.
            billing_country (str): Billing country; required unless is_order_revamp=1 and shipping_is_billing is not 0.
            billing_phone (str): Billing phone. Non-revamp: required, exactly 10 digits when billing_country is India,
                numeric otherwise. Revamp with shipping_is_billing=0: same rules. Invalid domestic numbers fail with 422 'Phone
                number is in invalid format'.
            shipping_is_billing (bool): Required boolean (true/false/1/0). When true the billing address doubles as
                shipping; when false the shipping_* block is required.
            order_items (list[UpdateOrderBodyOrderItemsItem]): Line items to replace on the order. SKUs must be unique
                across items unless is_document is truthy (400 otherwise). Not validated (rule blanked) when
                shipping_method=B2B, where items are derived from boxes.*.innerDetails instead.
            payment_method (str): Payment method (COD or Prepaid). Only prepaid is accepted when shipping_country is
                international. COD with a grand total of 0 or less is rejected with 400. The value is validated on every update;
                whether it is applied to the order may depend on your account settings.
            sub_total (float): Order sub total (required numeric; blanked for B2B). Grand total must be > 0 for COD, and
                sub_total and grand total must be > 0 for international destinations. Must be > partial_cod_collected when that
                is supplied.
            length (float): Package length in cm; minimum 0.5. Required (unless skip_dimensions is true, or shipping_method
                is B2B or HL). At most one of length, breadth and height may equal 1.
            breadth (float): Package breadth in cm; same rules as length.
            height (float): Package height in cm; same rules as length.
            pickup_location (str | Unset): Pickup location code. If it does not match an active pickup address for the
                company, the endpoint returns 200 with {message, data:[pickup locations]} instead of updating.
            channel_id (int | Unset): Optional custom channel id used to scope the order lookup; when > 0 the channel must
                match.
            comment (str | Unset): Order comment. Accepted for compatibility; this operation does not read it.
            billing_address_2 (str | Unset): Billing address line 2.
            billing_city (str | Unset): Billing city; required when is_order_revamp is 1 and shipping_is_billing is 0.
            billing_email (str | Unset): Billing email; defaults to noreply@shiprocket.com when empty.
            shipping_customer_name (str | Unset): Shipping customer first name; required when is_order_revamp is 1 (max 35
                characters for CargoX international_order_type orders), or when shipping_is_billing is 0 and shipping_country is
                India otherwise.
            shipping_last_name (str | Unset): Shipping customer last name; must be present (may be empty) when
                is_order_revamp=1.
            shipping_address (str | Unset): Shipping address line 1; combined with shipping_address_2 must be 3-190 chars.
                For international non-EU/EORI destinations must be at least 5 chars containing a number and a space (400
                otherwise).
            shipping_address_2 (str | Unset): Shipping address line 2.
            shipping_city (str | Unset): Shipping city; required when is_order_revamp is 1, or when shipping_is_billing is 0
                for India destinations otherwise.
            shipping_pincode (str | Unset): Shipping postal code. Required 6-digit numeric >= 100000 when shipping_country
                is India (revamp always; non-revamp when shipping_is_billing=0).
            shipping_country (str | Unset): Shipping country; required when is_order_revamp=1 or (non-revamp) when
                shipping_is_billing=0 and the value is India. Any value other than India/IN triggers international validation
                (Prepaid only, 8+ digit HSN, weight <= 10000, invoice-number format rules).
            shipping_state (str | Unset): Shipping state; required when is_order_revamp is 1 and shipping_country is India,
                or when shipping_is_billing is 0 and shipping_country is India otherwise.
            shipping_email (str | Unset): Shipping email; required when shipping_is_billing is 0 and shipping_country is
                India (unless is_order_revamp is 1). Defaults to noreply@shiprocket.com when shipping_is_billing is false and it
                is empty.
            shipping_phone (str | Unset): Shipping phone. Required when is_order_revamp=1 or when shipping_is_billing=0:
                exactly 10 digits for India, numeric/digit-validated for other countries.
            is_document (bool | Unset): Document shipment flag (defaults to 0). Relaxes sku/selling_price requirements and
                the duplicate-SKU check; makes weight required > 0.
            shipping_charges (float | Unset): Shipping charges collected from buyer (nullable, used in grand-total check).
            giftwrap_charges (float | Unset): Gift wrap charges (nullable numeric).
            transaction_charges (float | Unset): Transaction charges (nullable numeric).
            total_discount (float | Unset): Total order-level discount (nullable numeric).
            weight (float | Unset): Package weight in kg. Required and greater than 0 unless skip_weight is true or
                shipping_method is B2B. Max 1000 domestic, 10000 international. Document shipments over 5 kg are rejected with
                400. After AWB assignment, weight, length, breadth and height are all required and greater than 0.
            skip_weight (bool | Unset): When true, weight becomes optional.
            skip_dimensions (bool | Unset): When true, length, breadth and height become optional. Forced to 1 for
                hyperlocal (shipping_method=HL) orders.
            package_count (int | Unset): Number of packages for domestic multi-package orders, 2 to 20. Not validated for
                international orders. Reported under `not_updated_fields` in the response because it is not on the update
                whitelist, even though it is applied.
            is_order_revamp (UpdateOrderBodyIsOrderRevamp | Unset): When 1 the shipping_* block is mandatory and billing_*
                only when shipping_is_billing=0; otherwise the billing_* block is mandatory and shipping_* required when
                shipping_is_billing=0.
            verbose (bool | Unset): When truthy, business-rule errors are returned as a structured payload with error_code
                and an errors map instead of a plain 400 message. Applies only to business-rule errors raised through the
                custom-error path (for example hyperlocal COD limits, document weight, product creation). Field-validation
                errors keep their usual `Oops! Invalid Data.` shape.
            billing_alternate_phone (str | Unset): Alternate billing phone, numeric, exactly 10 digits (numeric only for
                non-India billing countries). Reported under `not_updated_fields` in the response because it is not on the
                update whitelist, even though it is applied.
            shipping_method (str | Unset): Shipping method code. 'B2B' switches to box-based validation and drops the
                order_items, dimension, weight and sub_total rules; 'HL' (hyperlocal) forces skip_dimensions, defaults weight to
                0.5 and applies hyperlocal COD limits; 'SL' skips the order_type check. The stored shipping method itself
                changes only when a hyperlocal order is switched back to the default method; other values drive validation but
                do not rewrite the stored method.
            channel_invoice_url (str | Unset): URL of the seller invoice.
            order_type (UpdateOrderBodyOrderType | Unset): Order type, compared case-insensitively; validated unless
                shipping_method is SL. Any other value yields 400. Validated only: an invalid value is rejected with 400, but a
                valid value is not saved by this operation (only order creation stores it).
            lang (str | Unset): Locale for translated error messages (default en).
            latitude (float | Unset): Required for hyperlocal (`shipping_method=HL`) orders; when sent, the pincode becomes
                optional. Must be within India (between 8.4 and 37.6). Not saved by this operation. May depend on your account
                settings.
            longitude (float | Unset): Required for hyperlocal (`shipping_method=HL`) orders; when sent, the pincode becomes
                optional. Not saved by this operation. May depend on your account settings.
            company_name (str | Unset): Required for B2B shipping_method. Required together with `customer_gstin` when
                `shipping_method` is B2B. Stored in the order metadata; the company name inside the shipment delivery address is
                reset to empty by every update.
            customer_gstin (str | Unset): Required together with `company_name` when `shipping_method` is B2B. Saved on the
                order; every update clears the GSTIN held on the shipment, so afterwards the value is only readable from the
                order.
            cod_charges (float | Unset): Cash-on-delivery charge collected from the buyer; added to the order total.
                Reported under `not_updated_fields` in the response because it is not on the update whitelist, even though it is
                applied.
            billing_isd_code (str | Unset): ISD (country calling) code of the billing phone, for example `91`. Defaults to
                the billing country's code. Reported under `not_updated_fields` in the response because it is not on the update
                whitelist, even though it is applied.
            isd_code (str | Unset): ISD (country calling) code of the shipping phone, for example `91`. Stored only when
                `is_order_revamp` is 1; ignored otherwise on this operation.
            reseller_name (str | Unset): Reseller name shown on the shipment when you ship on behalf of a reseller. Reported
                under `not_updated_fields` in the response because it is not on the update whitelist, even though it is applied.
            ewaybill_no (str | Unset): E-way bill number when applicable; not validated. Stored in the order metadata only.
                Every call to this operation clears the shipment-level e-way bill number (whether or not you send this key), so
                it is only readable from the order metadata afterwards.
     """

    order_id: str
    order_date: str
    billing_customer_name: str
    billing_last_name: str
    billing_address: str
    billing_pincode: str
    billing_state: str
    billing_country: str
    billing_phone: str
    shipping_is_billing: bool
    order_items: list[UpdateOrderBodyOrderItemsItem]
    payment_method: str
    sub_total: float
    length: float
    breadth: float
    height: float
    pickup_location: str | Unset = UNSET
    channel_id: int | Unset = UNSET
    comment: str | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    billing_city: str | Unset = UNSET
    billing_email: str | Unset = UNSET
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
    is_document: bool | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    total_discount: float | Unset = UNSET
    weight: float | Unset = UNSET
    skip_weight: bool | Unset = UNSET
    skip_dimensions: bool | Unset = UNSET
    package_count: int | Unset = UNSET
    is_order_revamp: UpdateOrderBodyIsOrderRevamp | Unset = UNSET
    verbose: bool | Unset = UNSET
    billing_alternate_phone: str | Unset = UNSET
    shipping_method: str | Unset = UNSET
    channel_invoice_url: str | Unset = UNSET
    order_type: UpdateOrderBodyOrderType | Unset = UNSET
    lang: str | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    company_name: str | Unset = UNSET
    customer_gstin: str | Unset = UNSET
    cod_charges: float | Unset = UNSET
    billing_isd_code: str | Unset = UNSET
    isd_code: str | Unset = UNSET
    reseller_name: str | Unset = UNSET
    ewaybill_no: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_order_body_order_items_item import UpdateOrderBodyOrderItemsItem # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date

        billing_customer_name = self.billing_customer_name

        billing_last_name = self.billing_last_name

        billing_address = self.billing_address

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

        pickup_location = self.pickup_location

        channel_id = self.channel_id

        comment = self.comment

        billing_address_2 = self.billing_address_2

        billing_city = self.billing_city

        billing_email = self.billing_email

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

        is_document = self.is_document

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        transaction_charges = self.transaction_charges

        total_discount = self.total_discount

        weight = self.weight

        skip_weight = self.skip_weight

        skip_dimensions = self.skip_dimensions

        package_count = self.package_count

        is_order_revamp: int | Unset = UNSET
        if not isinstance(self.is_order_revamp, Unset):
            is_order_revamp = self.is_order_revamp


        verbose = self.verbose

        billing_alternate_phone = self.billing_alternate_phone

        shipping_method = self.shipping_method

        channel_invoice_url = self.channel_invoice_url

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type


        lang = self.lang

        latitude = self.latitude

        longitude = self.longitude

        company_name = self.company_name

        customer_gstin = self.customer_gstin

        cod_charges = self.cod_charges

        billing_isd_code = self.billing_isd_code

        isd_code = self.isd_code

        reseller_name = self.reseller_name

        ewaybill_no = self.ewaybill_no


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "order_date": order_date,
            "billing_customer_name": billing_customer_name,
            "billing_last_name": billing_last_name,
            "billing_address": billing_address,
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
        })
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if comment is not UNSET:
            field_dict["comment"] = comment
        if billing_address_2 is not UNSET:
            field_dict["billing_address_2"] = billing_address_2
        if billing_city is not UNSET:
            field_dict["billing_city"] = billing_city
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
        if is_document is not UNSET:
            field_dict["is_document"] = is_document
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if transaction_charges is not UNSET:
            field_dict["transaction_charges"] = transaction_charges
        if total_discount is not UNSET:
            field_dict["total_discount"] = total_discount
        if weight is not UNSET:
            field_dict["weight"] = weight
        if skip_weight is not UNSET:
            field_dict["skip_weight"] = skip_weight
        if skip_dimensions is not UNSET:
            field_dict["skip_dimensions"] = skip_dimensions
        if package_count is not UNSET:
            field_dict["package_count"] = package_count
        if is_order_revamp is not UNSET:
            field_dict["is_order_revamp"] = is_order_revamp
        if verbose is not UNSET:
            field_dict["verbose"] = verbose
        if billing_alternate_phone is not UNSET:
            field_dict["billing_alternate_phone"] = billing_alternate_phone
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if channel_invoice_url is not UNSET:
            field_dict["channel_invoice_url"] = channel_invoice_url
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if lang is not UNSET:
            field_dict["lang"] = lang
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if customer_gstin is not UNSET:
            field_dict["customer_gstin"] = customer_gstin
        if cod_charges is not UNSET:
            field_dict["cod_charges"] = cod_charges
        if billing_isd_code is not UNSET:
            field_dict["billing_isd_code"] = billing_isd_code
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if reseller_name is not UNSET:
            field_dict["reseller_name"] = reseller_name
        if ewaybill_no is not UNSET:
            field_dict["ewaybill_no"] = ewaybill_no

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_order_body_order_items_item import UpdateOrderBodyOrderItemsItem # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = d.pop("order_date")

        billing_customer_name = d.pop("billing_customer_name")

        billing_last_name = d.pop("billing_last_name")

        billing_address = d.pop("billing_address")

        billing_pincode = d.pop("billing_pincode")

        billing_state = d.pop("billing_state")

        billing_country = d.pop("billing_country")

        billing_phone = d.pop("billing_phone")

        shipping_is_billing = d.pop("shipping_is_billing")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = UpdateOrderBodyOrderItemsItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        payment_method = d.pop("payment_method")

        sub_total = d.pop("sub_total")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        pickup_location = d.pop("pickup_location", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        comment = d.pop("comment", UNSET)

        billing_address_2 = d.pop("billing_address_2", UNSET)

        billing_city = d.pop("billing_city", UNSET)

        billing_email = d.pop("billing_email", UNSET)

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

        is_document = d.pop("is_document", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        weight = d.pop("weight", UNSET)

        skip_weight = d.pop("skip_weight", UNSET)

        skip_dimensions = d.pop("skip_dimensions", UNSET)

        package_count = d.pop("package_count", UNSET)

        _is_order_revamp = d.pop("is_order_revamp", UNSET)
        is_order_revamp: UpdateOrderBodyIsOrderRevamp | Unset
        if isinstance(_is_order_revamp,  Unset):
            is_order_revamp = UNSET
        else:
            is_order_revamp = check_update_order_body_is_order_revamp(_is_order_revamp)




        verbose = d.pop("verbose", UNSET)

        billing_alternate_phone = d.pop("billing_alternate_phone", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        channel_invoice_url = d.pop("channel_invoice_url", UNSET)

        _order_type = d.pop("order_type", UNSET)
        order_type: UpdateOrderBodyOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_update_order_body_order_type(_order_type)




        lang = d.pop("lang", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        company_name = d.pop("company_name", UNSET)

        customer_gstin = d.pop("customer_gstin", UNSET)

        cod_charges = d.pop("cod_charges", UNSET)

        billing_isd_code = d.pop("billing_isd_code", UNSET)

        isd_code = d.pop("isd_code", UNSET)

        reseller_name = d.pop("reseller_name", UNSET)

        ewaybill_no = d.pop("ewaybill_no", UNSET)

        update_order_body = cls(
            order_id=order_id,
            order_date=order_date,
            billing_customer_name=billing_customer_name,
            billing_last_name=billing_last_name,
            billing_address=billing_address,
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
            pickup_location=pickup_location,
            channel_id=channel_id,
            comment=comment,
            billing_address_2=billing_address_2,
            billing_city=billing_city,
            billing_email=billing_email,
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
            is_document=is_document,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            transaction_charges=transaction_charges,
            total_discount=total_discount,
            weight=weight,
            skip_weight=skip_weight,
            skip_dimensions=skip_dimensions,
            package_count=package_count,
            is_order_revamp=is_order_revamp,
            verbose=verbose,
            billing_alternate_phone=billing_alternate_phone,
            shipping_method=shipping_method,
            channel_invoice_url=channel_invoice_url,
            order_type=order_type,
            lang=lang,
            latitude=latitude,
            longitude=longitude,
            company_name=company_name,
            customer_gstin=customer_gstin,
            cod_charges=cod_charges,
            billing_isd_code=billing_isd_code,
            isd_code=isd_code,
            reseller_name=reseller_name,
            ewaybill_no=ewaybill_no,
        )


        update_order_body.additional_properties = d
        return update_order_body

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
