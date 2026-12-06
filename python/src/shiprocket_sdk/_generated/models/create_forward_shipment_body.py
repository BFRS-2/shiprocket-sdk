from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_forward_shipment_body_mode import check_create_forward_shipment_body_mode
from ..models.create_forward_shipment_body_mode import CreateForwardShipmentBodyMode
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.create_forward_shipment_body_order_items_item import CreateForwardShipmentBodyOrderItemsItem
  from ..models.create_forward_shipment_body_udf_1 import CreateForwardShipmentBodyUdf1
  from ..models.create_forward_shipment_body_udf_2 import CreateForwardShipmentBodyUdf2
  from ..models.create_forward_shipment_body_udf_3 import CreateForwardShipmentBodyUdf3
  from ..models.create_forward_shipment_body_udf_4 import CreateForwardShipmentBodyUdf4
  from ..models.vendor_details import VendorDetails





T = TypeVar("T", bound="CreateForwardShipmentBody")



@_attrs_define
class CreateForwardShipmentBody:
    """ 
        Attributes:
            order_id (str): The custom reference id you want to assign to the order. Required; max 50 characters, cannot
                start with ?, ! or = and cannot contain + \\ , * ^ %. A second request with the same order_id within 60 seconds
                is answered as a duplicate request.
            order_date (datetime.date): The date of the creation of the order, in yyyy-mm-dd format. The date cannot be more
                than 6 months before today.
            billing_customer_name (str): The first name of the customer to be billed. Required.
            billing_last_name (str): The last name of the billing customer. Required key; the value may be empty.
            billing_address (str): The primary billing address. Required.
            billing_city (str): The billing city. Required; max 40 characters.
            billing_state (str): The billing address state. Required.
            billing_country (str): The billing address country. Required. For India the pincode must be a 6-digit number and
                the phone a 10-digit number.
            billing_pincode (str): The pincode of the billing address. For India: required, a 6-digit number (100000 or
                more). For other countries: required, up to 20 characters, when the country uses postcodes.
            billing_email (str): The billing customer email.
            billing_phone (str): The billing customer phone. Required; exactly 10 digits for India, numeric for other
                countries.
            shipping_is_billing (bool): Whether shipping details are the same as billing details. true for yes, false for
                no. Required. When it is 0/false the shipping name, address, city, state, country, pincode and phone become
                required.
            order_items (list[CreateForwardShipmentBodyOrderItemsItem]): Line items of the order.
            payment_method (str): If the payment method is Cash on delivery (COD) or Prepaid. Required.
            sub_total (float): The sub total amount in rupees. Required; numeric.
            weight (float): The weight of the shipment in kgs. Required; more than 0.
            length (float): The length of the shipment in cms. Required; at least 0.5.
            breadth (float): The breadth of the shipment in cms. Required; at least 0.5.
            height (float): The height of the shipment in cms. Required; at least 0.5.
            pickup_location (str): The pickup location name. Equal to an existing pickup location. If you use
                'vendor_details' to add a new location, it must be equal to the new pickup location name. Required: an empty
                value is refused with 'Pickup Location is mandatory!!!'.
            request_pickup (bool | Unset): Use false if you don't want to request pickup. Default value is true. Send JSON
                false or 0; the string "false" counts as true.
            print_label (bool | Unset): Use false if you don't want to print the label. Default value is true. Send JSON
                false or 0; the string "false" counts as true.
            generate_manifest (bool | Unset): Use false if you don't want to generate the manifest. Default value is true.
                Send JSON false or 0; the string "false" counts as true.
            ewaybill_no (str | Unset): 12-digit e-way bill number; when sent, ewaybill_invoice and ewaybill_url are
                required.
            courier_id (int | Unset): The courier id of the courier you want to assign. Refer to the serviceability API to
                get the id. Must be an existing courier id.
            mode (CreateForwardShipmentBodyMode | Unset): The mode of shipment, either surface or air. Value: Surface or Air
                (any case). Used only for the automatic courier selection when courier_id is not sent.
            reseller_name (str | Unset): The 'from' name to print on the label when you ship on behalf of a reseller or
                vendor, in the format 'Reseller: [name]'.
            isd_code (str | Unset): The ISD code of the customer's phone number, for example 91.
            billing_isd_code (str | Unset): The billing ISD code, for example 91. Defaults to the billing country's code.
            channel_id (int | Unset): The channel id of the specific channel. Use the Channels API to get the id. Must be an
                existing channel id.
            company_name (str | Unset): Name of the company.
            billing_address_2 (str | Unset): Additional billing address details. Max 190 characters.
            billing_alternate_phone (str | Unset): The billing customer alternate phone.
            shipping_customer_name (str | Unset): Shipping customer's first name. Required in case billing is not same as
                shipping.
            shipping_last_name (str | Unset): Shipping last name.
            shipping_address (str | Unset): The shipping address. Required in case billing is not same as shipping.
            shipping_address_2 (str | Unset): Additional shipping address details. Max 190 characters.
            shipping_city (str | Unset): The shipping city. Required in case billing is not same as shipping; max 40
                characters.
            shipping_state (str | Unset): The state of the shipping address. Required in case billing is not same as
                shipping.
            shipping_country (str | Unset): The shipping address country. Required in case billing is not same as shipping.
            shipping_pincode (str | Unset): Shipping pincode. Required in case billing is not same as shipping: a 6-digit
                number (100000 or more) for India; up to 20 characters for other countries that use postcodes.
            shipping_email (str | Unset): The email of the shipping customer. Required when the shipping address is not the
                same as the billing address.
            shipping_phone (str | Unset): The phone number of the shipping customer. Required in case billing is not same as
                shipping: exactly 10 digits for India, numeric for other countries.
            shipping_charges (float | Unset): The shipping charges if any in rupees.
            giftwrap_charges (float | Unset): The gift-wrap charges if any in rupees.
            transaction_charges (float | Unset): The transaction charges if any in rupees.
            total_discount (float | Unset): The discount amount in rupees; 0 or greater.
            customer_gstin (str | Unset): Goods and Services Tax Identification Number of the buyer.
            vendor_details (VendorDetails | Unset): Array containing further parameters. Use to assign/add a new pickup
                location to your account. When present, its email, phone, name, address, city, state, country, pin_code and
                pickup_location become required.
            udf1 (CreateForwardShipmentBodyUdf1 | Unset): User-defined field slot 1. Send an object `{"key": "...", "value":
                "..."}` (not a plain string); `key` 1-25 characters, `value` up to 250.
            udf2 (CreateForwardShipmentBodyUdf2 | Unset): User-defined field slot 2. Send an object `{"key": "...", "value":
                "..."}` (not a plain string); `key` 1-25 characters, `value` up to 250.
            udf3 (CreateForwardShipmentBodyUdf3 | Unset): User-defined field slot 3. Send an object `{"key": "...", "value":
                "..."}` (not a plain string); `key` 1-25 characters, `value` up to 250.
            udf4 (CreateForwardShipmentBodyUdf4 | Unset): User-defined field slot 4. Send an object `{"key": "...", "value":
                "..."}` (not a plain string); `key` 1-25 characters, `value` up to 250.
            ewaybill_invoice (str | Unset): Invoice number for the e-way bill. Required (with `ewaybill_url`) whenever
                `ewaybill_no` is sent; must be a downloadable PDF URL.
            ewaybill_url (str | Unset): URL of the e-way bill document. Required (with `ewaybill_invoice`) whenever
                `ewaybill_no` is sent; must be a downloadable URL.
            shipping_service_type (str | Unset): Delivery priority for the shipment. Send one of the priority values
                Shiprocket accepts. Accepted values: `NDD`, `SDD`, `TDD`, `EXPRESS`, `STD`, `SD`, `HL`.
            is_document (bool | Unset): To create a document order: 1 or 0.
            latitude (float | Unset): Destination (shipping address) latitude. Mandatory in case of hyperlocal shipments.
            longitude (float | Unset): Destination (shipping address) longitude. Mandatory in case of hyperlocal shipments.
            order_type (str | Unset): Key to differentiate between Essentials or Non Essentials shipments. Send `ESSENTIALS`
                (or `1`) or `NON ESSENTIALS` (or `0`); the words are not case sensitive. Blank values are allowed; any other
                value is refused with 400 'Order type should be ESSENTIALS or NON ESSENTIALS.'
            what3words_address (str | Unset): what3words address of the delivery location (three words separated by dots,
                for example `index.home.raft`). Stored with the order and passed to Blue Dart as an additional consignee address
                hint; other couriers ignore it.
     """

    order_id: str
    order_date: datetime.date
    billing_customer_name: str
    billing_last_name: str
    billing_address: str
    billing_city: str
    billing_state: str
    billing_country: str
    billing_pincode: str
    billing_email: str
    billing_phone: str
    shipping_is_billing: bool
    order_items: list[CreateForwardShipmentBodyOrderItemsItem]
    payment_method: str
    sub_total: float
    weight: float
    length: float
    breadth: float
    height: float
    pickup_location: str
    request_pickup: bool | Unset = UNSET
    print_label: bool | Unset = UNSET
    generate_manifest: bool | Unset = UNSET
    ewaybill_no: str | Unset = UNSET
    courier_id: int | Unset = UNSET
    mode: CreateForwardShipmentBodyMode | Unset = UNSET
    reseller_name: str | Unset = UNSET
    isd_code: str | Unset = UNSET
    billing_isd_code: str | Unset = UNSET
    channel_id: int | Unset = UNSET
    company_name: str | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    billing_alternate_phone: str | Unset = UNSET
    shipping_customer_name: str | Unset = UNSET
    shipping_last_name: str | Unset = UNSET
    shipping_address: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_city: str | Unset = UNSET
    shipping_state: str | Unset = UNSET
    shipping_country: str | Unset = UNSET
    shipping_pincode: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    shipping_phone: str | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    transaction_charges: float | Unset = UNSET
    total_discount: float | Unset = UNSET
    customer_gstin: str | Unset = UNSET
    vendor_details: VendorDetails | Unset = UNSET
    udf1: CreateForwardShipmentBodyUdf1 | Unset = UNSET
    udf2: CreateForwardShipmentBodyUdf2 | Unset = UNSET
    udf3: CreateForwardShipmentBodyUdf3 | Unset = UNSET
    udf4: CreateForwardShipmentBodyUdf4 | Unset = UNSET
    ewaybill_invoice: str | Unset = UNSET
    ewaybill_url: str | Unset = UNSET
    shipping_service_type: str | Unset = UNSET
    is_document: bool | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    order_type: str | Unset = UNSET
    what3words_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_forward_shipment_body_order_items_item import CreateForwardShipmentBodyOrderItemsItem # noqa: PLC0415
        from ..models.create_forward_shipment_body_udf_1 import CreateForwardShipmentBodyUdf1 # noqa: PLC0415
        from ..models.create_forward_shipment_body_udf_2 import CreateForwardShipmentBodyUdf2 # noqa: PLC0415
        from ..models.create_forward_shipment_body_udf_3 import CreateForwardShipmentBodyUdf3 # noqa: PLC0415
        from ..models.create_forward_shipment_body_udf_4 import CreateForwardShipmentBodyUdf4 # noqa: PLC0415
        from ..models.vendor_details import VendorDetails # noqa: PLC0415
        order_id = self.order_id

        order_date = self.order_date.isoformat()

        billing_customer_name = self.billing_customer_name

        billing_last_name = self.billing_last_name

        billing_address = self.billing_address

        billing_city = self.billing_city

        billing_state = self.billing_state

        billing_country = self.billing_country

        billing_pincode = self.billing_pincode

        billing_email = self.billing_email

        billing_phone = self.billing_phone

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

        pickup_location = self.pickup_location

        request_pickup = self.request_pickup

        print_label = self.print_label

        generate_manifest = self.generate_manifest

        ewaybill_no = self.ewaybill_no

        courier_id = self.courier_id

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode


        reseller_name = self.reseller_name

        isd_code = self.isd_code

        billing_isd_code = self.billing_isd_code

        channel_id = self.channel_id

        company_name = self.company_name

        billing_address_2 = self.billing_address_2

        billing_alternate_phone = self.billing_alternate_phone

        shipping_customer_name = self.shipping_customer_name

        shipping_last_name = self.shipping_last_name

        shipping_address = self.shipping_address

        shipping_address_2 = self.shipping_address_2

        shipping_city = self.shipping_city

        shipping_state = self.shipping_state

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_email = self.shipping_email

        shipping_phone = self.shipping_phone

        shipping_charges = self.shipping_charges

        giftwrap_charges = self.giftwrap_charges

        transaction_charges = self.transaction_charges

        total_discount = self.total_discount

        customer_gstin = self.customer_gstin

        vendor_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vendor_details, Unset):
            vendor_details = self.vendor_details.to_dict()

        udf1: dict[str, Any] | Unset = UNSET
        if not isinstance(self.udf1, Unset):
            udf1 = self.udf1.to_dict()

        udf2: dict[str, Any] | Unset = UNSET
        if not isinstance(self.udf2, Unset):
            udf2 = self.udf2.to_dict()

        udf3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.udf3, Unset):
            udf3 = self.udf3.to_dict()

        udf4: dict[str, Any] | Unset = UNSET
        if not isinstance(self.udf4, Unset):
            udf4 = self.udf4.to_dict()

        ewaybill_invoice = self.ewaybill_invoice

        ewaybill_url = self.ewaybill_url

        shipping_service_type = self.shipping_service_type

        is_document = self.is_document

        latitude = self.latitude

        longitude = self.longitude

        order_type = self.order_type

        what3words_address = self.what3words_address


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
            "billing_email": billing_email,
            "billing_phone": billing_phone,
            "shipping_is_billing": shipping_is_billing,
            "order_items": order_items,
            "payment_method": payment_method,
            "sub_total": sub_total,
            "weight": weight,
            "length": length,
            "breadth": breadth,
            "height": height,
            "pickup_location": pickup_location,
        })
        if request_pickup is not UNSET:
            field_dict["request_pickup"] = request_pickup
        if print_label is not UNSET:
            field_dict["print_label"] = print_label
        if generate_manifest is not UNSET:
            field_dict["generate_manifest"] = generate_manifest
        if ewaybill_no is not UNSET:
            field_dict["ewaybill_no"] = ewaybill_no
        if courier_id is not UNSET:
            field_dict["courier_id"] = courier_id
        if mode is not UNSET:
            field_dict["mode"] = mode
        if reseller_name is not UNSET:
            field_dict["reseller_name"] = reseller_name
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if billing_isd_code is not UNSET:
            field_dict["billing_isd_code"] = billing_isd_code
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if billing_address_2 is not UNSET:
            field_dict["billing_address_2"] = billing_address_2
        if billing_alternate_phone is not UNSET:
            field_dict["billing_alternate_phone"] = billing_alternate_phone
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
        if shipping_state is not UNSET:
            field_dict["shipping_state"] = shipping_state
        if shipping_country is not UNSET:
            field_dict["shipping_country"] = shipping_country
        if shipping_pincode is not UNSET:
            field_dict["shipping_pincode"] = shipping_pincode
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
        if customer_gstin is not UNSET:
            field_dict["customer_gstin"] = customer_gstin
        if vendor_details is not UNSET:
            field_dict["vendor_details"] = vendor_details
        if udf1 is not UNSET:
            field_dict["udf1"] = udf1
        if udf2 is not UNSET:
            field_dict["udf2"] = udf2
        if udf3 is not UNSET:
            field_dict["udf3"] = udf3
        if udf4 is not UNSET:
            field_dict["udf4"] = udf4
        if ewaybill_invoice is not UNSET:
            field_dict["ewaybill_invoice"] = ewaybill_invoice
        if ewaybill_url is not UNSET:
            field_dict["ewaybill_url"] = ewaybill_url
        if shipping_service_type is not UNSET:
            field_dict["shipping_service_type"] = shipping_service_type
        if is_document is not UNSET:
            field_dict["is_document"] = is_document
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if what3words_address is not UNSET:
            field_dict["what3words_address"] = what3words_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_forward_shipment_body_order_items_item import CreateForwardShipmentBodyOrderItemsItem # noqa: PLC0415
        from ..models.create_forward_shipment_body_udf_1 import CreateForwardShipmentBodyUdf1 # noqa: PLC0415
        from ..models.create_forward_shipment_body_udf_2 import CreateForwardShipmentBodyUdf2 # noqa: PLC0415
        from ..models.create_forward_shipment_body_udf_3 import CreateForwardShipmentBodyUdf3 # noqa: PLC0415
        from ..models.create_forward_shipment_body_udf_4 import CreateForwardShipmentBodyUdf4 # noqa: PLC0415
        from ..models.vendor_details import VendorDetails # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        order_date = datetime.date.fromisoformat(d.pop("order_date"))




        billing_customer_name = d.pop("billing_customer_name")

        billing_last_name = d.pop("billing_last_name")

        billing_address = d.pop("billing_address")

        billing_city = d.pop("billing_city")

        billing_state = d.pop("billing_state")

        billing_country = d.pop("billing_country")

        billing_pincode = d.pop("billing_pincode")

        billing_email = d.pop("billing_email")

        billing_phone = d.pop("billing_phone")

        shipping_is_billing = d.pop("shipping_is_billing")

        order_items = []
        _order_items = d.pop("order_items")
        for order_items_item_data in (_order_items):
            order_items_item = CreateForwardShipmentBodyOrderItemsItem.from_dict(order_items_item_data)



            order_items.append(order_items_item)


        payment_method = d.pop("payment_method")

        sub_total = d.pop("sub_total")

        weight = d.pop("weight")

        length = d.pop("length")

        breadth = d.pop("breadth")

        height = d.pop("height")

        pickup_location = d.pop("pickup_location")

        request_pickup = d.pop("request_pickup", UNSET)

        print_label = d.pop("print_label", UNSET)

        generate_manifest = d.pop("generate_manifest", UNSET)

        ewaybill_no = d.pop("ewaybill_no", UNSET)

        courier_id = d.pop("courier_id", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: CreateForwardShipmentBodyMode | Unset
        if isinstance(_mode,  Unset):
            mode = UNSET
        else:
            mode = check_create_forward_shipment_body_mode(_mode)




        reseller_name = d.pop("reseller_name", UNSET)

        isd_code = d.pop("isd_code", UNSET)

        billing_isd_code = d.pop("billing_isd_code", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        company_name = d.pop("company_name", UNSET)

        billing_address_2 = d.pop("billing_address_2", UNSET)

        billing_alternate_phone = d.pop("billing_alternate_phone", UNSET)

        shipping_customer_name = d.pop("shipping_customer_name", UNSET)

        shipping_last_name = d.pop("shipping_last_name", UNSET)

        shipping_address = d.pop("shipping_address", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_city = d.pop("shipping_city", UNSET)

        shipping_state = d.pop("shipping_state", UNSET)

        shipping_country = d.pop("shipping_country", UNSET)

        shipping_pincode = d.pop("shipping_pincode", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        shipping_phone = d.pop("shipping_phone", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        transaction_charges = d.pop("transaction_charges", UNSET)

        total_discount = d.pop("total_discount", UNSET)

        customer_gstin = d.pop("customer_gstin", UNSET)

        _vendor_details = d.pop("vendor_details", UNSET)
        vendor_details: VendorDetails | Unset
        if isinstance(_vendor_details,  Unset):
            vendor_details = UNSET
        else:
            vendor_details = VendorDetails.from_dict(_vendor_details)




        _udf1 = d.pop("udf1", UNSET)
        udf1: CreateForwardShipmentBodyUdf1 | Unset
        if isinstance(_udf1,  Unset):
            udf1 = UNSET
        else:
            udf1 = CreateForwardShipmentBodyUdf1.from_dict(_udf1)




        _udf2 = d.pop("udf2", UNSET)
        udf2: CreateForwardShipmentBodyUdf2 | Unset
        if isinstance(_udf2,  Unset):
            udf2 = UNSET
        else:
            udf2 = CreateForwardShipmentBodyUdf2.from_dict(_udf2)




        _udf3 = d.pop("udf3", UNSET)
        udf3: CreateForwardShipmentBodyUdf3 | Unset
        if isinstance(_udf3,  Unset):
            udf3 = UNSET
        else:
            udf3 = CreateForwardShipmentBodyUdf3.from_dict(_udf3)




        _udf4 = d.pop("udf4", UNSET)
        udf4: CreateForwardShipmentBodyUdf4 | Unset
        if isinstance(_udf4,  Unset):
            udf4 = UNSET
        else:
            udf4 = CreateForwardShipmentBodyUdf4.from_dict(_udf4)




        ewaybill_invoice = d.pop("ewaybill_invoice", UNSET)

        ewaybill_url = d.pop("ewaybill_url", UNSET)

        shipping_service_type = d.pop("shipping_service_type", UNSET)

        is_document = d.pop("is_document", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        order_type = d.pop("order_type", UNSET)

        what3words_address = d.pop("what3words_address", UNSET)

        create_forward_shipment_body = cls(
            order_id=order_id,
            order_date=order_date,
            billing_customer_name=billing_customer_name,
            billing_last_name=billing_last_name,
            billing_address=billing_address,
            billing_city=billing_city,
            billing_state=billing_state,
            billing_country=billing_country,
            billing_pincode=billing_pincode,
            billing_email=billing_email,
            billing_phone=billing_phone,
            shipping_is_billing=shipping_is_billing,
            order_items=order_items,
            payment_method=payment_method,
            sub_total=sub_total,
            weight=weight,
            length=length,
            breadth=breadth,
            height=height,
            pickup_location=pickup_location,
            request_pickup=request_pickup,
            print_label=print_label,
            generate_manifest=generate_manifest,
            ewaybill_no=ewaybill_no,
            courier_id=courier_id,
            mode=mode,
            reseller_name=reseller_name,
            isd_code=isd_code,
            billing_isd_code=billing_isd_code,
            channel_id=channel_id,
            company_name=company_name,
            billing_address_2=billing_address_2,
            billing_alternate_phone=billing_alternate_phone,
            shipping_customer_name=shipping_customer_name,
            shipping_last_name=shipping_last_name,
            shipping_address=shipping_address,
            shipping_address_2=shipping_address_2,
            shipping_city=shipping_city,
            shipping_state=shipping_state,
            shipping_country=shipping_country,
            shipping_pincode=shipping_pincode,
            shipping_email=shipping_email,
            shipping_phone=shipping_phone,
            shipping_charges=shipping_charges,
            giftwrap_charges=giftwrap_charges,
            transaction_charges=transaction_charges,
            total_discount=total_discount,
            customer_gstin=customer_gstin,
            vendor_details=vendor_details,
            udf1=udf1,
            udf2=udf2,
            udf3=udf3,
            udf4=udf4,
            ewaybill_invoice=ewaybill_invoice,
            ewaybill_url=ewaybill_url,
            shipping_service_type=shipping_service_type,
            is_document=is_document,
            latitude=latitude,
            longitude=longitude,
            order_type=order_type,
            what3words_address=what3words_address,
        )


        create_forward_shipment_body.additional_properties = d
        return create_forward_shipment_body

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
