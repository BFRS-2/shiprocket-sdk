from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_return_order_body_action_item import check_update_return_order_body_action_item
from ..models.update_return_order_body_action_item import UpdateReturnOrderBodyActionItem
from ..models.update_return_order_body_commodity import check_update_return_order_body_commodity
from ..models.update_return_order_body_commodity import UpdateReturnOrderBodyCommodity
from ..models.update_return_order_body_mies import check_update_return_order_body_mies
from ..models.update_return_order_body_mies import UpdateReturnOrderBodyMies
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_return_order_body_data_item import UpdateReturnOrderBodyDataItem
  from ..models.update_return_order_body_franchisee_seller import UpdateReturnOrderBodyFranchiseeSeller
  from ..models.update_return_order_body_international_meta import UpdateReturnOrderBodyInternationalMeta
  from ..models.update_return_order_body_product_hsn_item import UpdateReturnOrderBodyProductHsnItem





T = TypeVar("T", bound="UpdateReturnOrderBody")



@_attrs_define
class UpdateReturnOrderBody:
    """ 
        Attributes:
            order_id (str): Your return order ID: the Shiprocket order id, or your own channel order id when no Shiprocket
                id matches. Required.
            action (list[UpdateReturnOrderBodyActionItem]): Pass an array of actions. Required. Allowed actions:
                product_details (edit the weight and dimensions) and warehouse_address (change the return address).
            payment_method (str | Unset): New payment mode for the order (used with action 'payment_method'). Rejected if
                already in that mode, if a COD charge is applied, for return orders, or once the shipment has progressed.
            pickup_location (str | Unset): Pickup code of an existing company pickup address (used with action
                'pickup_address'). Must exist and cannot be an SRF warehouse address; order must be New/Unmapped/Invoiced/On
                Hold.
            shipping_address (str | Unset): Consignee address line 1 (English only; address 1 + address 2 combined max 190
                characters).
            shipping_address_2 (str | Unset): Consignee address line 2 (English only).
            shipping_customer_name (str | Unset): Consignee name. Domestic orders allow only letters, spaces, dot,
                apostrophe and hyphen.
            shipping_phone (str | Unset): Consignee phone number; validated for format.
            shipping_isd_code (str | Unset): Consignee phone ISD code.
            shipping_city (str | Unset): Consignee city.
            shipping_state (str | Unset): Consignee state.
            shipping_country (str | Unset): Consignee country; also drives international vs domestic validation rules. COD
                orders cannot be moved outside India.
            shipping_pincode (str | Unset): Consignee postal code; validated against serviceable pincodes for international
                countries.
            shipping_email (str | Unset): Consignee email.
            billing_alt_phone (str | Unset): Alternate billing phone saved on the order during a shipping-address update.
            company_name (str | Unset): Consignee company name saved on the order during a shipping-address update.
            customer_gstin (str | Unset): Consignee GSTIN stored on order/shipment during a shipping-address update.
            isd_code (str | Unset): ISD code written to the shipment record during a shipping-address update.
            latitude (str | Unset): Consignee latitude saved on the order during a shipping-address update.
            longitude (str | Unset): Consignee longitude saved on the order during a shipping-address update.
            length (float | Unset): The length of the shipment in cms. Send it with breadth, height and weight when action
                includes product_details; the dimensions are updated only when all three are sent.
            breadth (float | Unset): The breadth of the shipment in cms. Send it with length, height and weight when action
                includes product_details.
            height (float | Unset): The height of the shipment in cms. Send it with length, breadth and weight when action
                includes product_details.
            weight (float | Unset): The weight of the shipment in kgs, used with action product_details. A value lower than
                a weight frozen on the order is not applied; the frozen weight stays.
            edit_data (bool | Unset): Forces the shipping-address branch to treat the address as edited even if no field
                changed.
            product_hsn (list[UpdateReturnOrderBodyProductHsnItem] | Unset): Per-product HSN / line item details (used with
                actions 'hsn_details', 'product_details' and 'inter_details').
            discount (float | Unset): Order-level discount.
            other_charges (float | Unset): Other charges.
            other_discount (float | Unset): Additional discount.
            giftwrap_charges (float | Unset): Gift wrap charges.
            shipping_charges (float | Unset): Shipping charges.
            total (float | Unset): The order total after the product and charge updates. Applied when line items are
                updated; may depend on your account settings.
            net_total (float | Unset): The net order total after the product and charge updates. Applied when line items are
                updated; may depend on your account settings.
            is_allopathic (bool | Unset): Marks the order as containing allopathic medicines; saved on the order when
                present.
            terms_of_invoice (str | Unset): International invoice terms (e.g. DDU); DDU on heavy shipments above the
                destination country's threshold is rejected.
            igst_payment_status (str | Unset): IGST payment status for international orders; 'paid' requires non-zero tax,
                and LUT/Bond ('B') requires lut_number for eBay orders.
            ioss (str | Unset): IOSS number (must start with IM followed by at least 10 digits; stored upper-cased).
            eori (str | Unset): EORI number.
            tax_id (str | Unset): Destination tax id.
            lut_number (str | Unset): LUT number, mandatory for eBay orders when igstPaymentStatus is payment against
                LUT/Bond.
            abn_number (str | Unset): Australian Business Number.
            swiss_vat (str | Unset): Swiss VAT number.
            vat_number (str | Unset): VAT number.
            voec (str | Unset): Norwegian VOEC number, saved with the order's international details.
            enable_sr_ioss (bool | Unset): Toggle SR-managed IOSS for international orders.
            enable_sr_eori (bool | Unset): Toggle SR-managed EORI for international orders.
            mies (UpdateReturnOrderBodyMies | Unset): MEIS flag.
            commodity (UpdateReturnOrderBodyCommodity | Unset): Commodity flag.
            purpose_of_shipment (str | Unset): Purpose of shipment; must be one of the order purpose constants. Changing
                away from cargo clears heavy/B2B/palletisation/self-drop flags.
            channel_invoice_no (str | Unset): Channel invoice number; max 30 alphanumeric/-/ characters, must be unique for
                the company. Applied only while the order is New.
            channel_invoice_date (str | Unset): Channel invoice date; cannot be in the future or older than one year.
                Applied only while the order is New.
            is_revenue_assured_opt (bool | Unset): Opt the order into revenue assurance VAS.
            custom_clearance_mode (str | Unset): Custom clearance mode for B2B international shipments.
            is_self_drop (bool | Unset): Self-drop flag for B2B international (truthy=>'1', else '0').
            is_palletisation (str | Unset): Palletisation flag for B2B international.
            international_meta (UpdateReturnOrderBodyInternationalMeta | Unset): Additional international shipping details,
                merged into what is already saved on the order.
            franchisee_seller (UpdateReturnOrderBodyFranchiseeSeller | Unset): Franchisee seller details stored with the
                international order.
            return_pickup_address (str | Unset): Return pickup address identifier (used with action 'return_pickup_address';
                order must be Return Pending/Initiated). The update itself runs whenever this field is present.
            return_pickup_address_2 (str | Unset): Return pickup address line 2.
            return_pickup_customer_name (str | Unset): Return pickup contact name.
            return_pickup_phone (str | Unset): Return pickup contact phone.
            return_pickup_email (str | Unset): Return pickup contact email.
            return_pickup_city (str | Unset): Return pickup city.
            return_pickup_state (str | Unset): Return pickup state.
            return_pickup_country (str | Unset): Country of the return pickup address; if international, the return pickup
                update is refused.
            return_pickup_pincode (str | Unset): Return pickup pincode.
            refund_mode (str | Unset): Refund mode for return orders (action 'refund_mode'); must be a known refund mode,
                bank detail or payout link.
            return_reason (int | Unset): Id of the return reason (return orders); processed whenever present.
            return_warehouse_id (int | Unset): Id of the pickup location to use as the new return address, with action
                warehouse_address. An unknown id answers 'Invalid Warehouse selected' for that action.
            data (list[UpdateReturnOrderBodyDataItem] | Unset): Product IMEI entries (action 'product_imei').
     """

    order_id: str
    action: list[UpdateReturnOrderBodyActionItem]
    payment_method: str | Unset = UNSET
    pickup_location: str | Unset = UNSET
    shipping_address: str | Unset = UNSET
    shipping_address_2: str | Unset = UNSET
    shipping_customer_name: str | Unset = UNSET
    shipping_phone: str | Unset = UNSET
    shipping_isd_code: str | Unset = UNSET
    shipping_city: str | Unset = UNSET
    shipping_state: str | Unset = UNSET
    shipping_country: str | Unset = UNSET
    shipping_pincode: str | Unset = UNSET
    shipping_email: str | Unset = UNSET
    billing_alt_phone: str | Unset = UNSET
    company_name: str | Unset = UNSET
    customer_gstin: str | Unset = UNSET
    isd_code: str | Unset = UNSET
    latitude: str | Unset = UNSET
    longitude: str | Unset = UNSET
    length: float | Unset = UNSET
    breadth: float | Unset = UNSET
    height: float | Unset = UNSET
    weight: float | Unset = UNSET
    edit_data: bool | Unset = UNSET
    product_hsn: list[UpdateReturnOrderBodyProductHsnItem] | Unset = UNSET
    discount: float | Unset = UNSET
    other_charges: float | Unset = UNSET
    other_discount: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    shipping_charges: float | Unset = UNSET
    total: float | Unset = UNSET
    net_total: float | Unset = UNSET
    is_allopathic: bool | Unset = UNSET
    terms_of_invoice: str | Unset = UNSET
    igst_payment_status: str | Unset = UNSET
    ioss: str | Unset = UNSET
    eori: str | Unset = UNSET
    tax_id: str | Unset = UNSET
    lut_number: str | Unset = UNSET
    abn_number: str | Unset = UNSET
    swiss_vat: str | Unset = UNSET
    vat_number: str | Unset = UNSET
    voec: str | Unset = UNSET
    enable_sr_ioss: bool | Unset = UNSET
    enable_sr_eori: bool | Unset = UNSET
    mies: UpdateReturnOrderBodyMies | Unset = UNSET
    commodity: UpdateReturnOrderBodyCommodity | Unset = UNSET
    purpose_of_shipment: str | Unset = UNSET
    channel_invoice_no: str | Unset = UNSET
    channel_invoice_date: str | Unset = UNSET
    is_revenue_assured_opt: bool | Unset = UNSET
    custom_clearance_mode: str | Unset = UNSET
    is_self_drop: bool | Unset = UNSET
    is_palletisation: str | Unset = UNSET
    international_meta: UpdateReturnOrderBodyInternationalMeta | Unset = UNSET
    franchisee_seller: UpdateReturnOrderBodyFranchiseeSeller | Unset = UNSET
    return_pickup_address: str | Unset = UNSET
    return_pickup_address_2: str | Unset = UNSET
    return_pickup_customer_name: str | Unset = UNSET
    return_pickup_phone: str | Unset = UNSET
    return_pickup_email: str | Unset = UNSET
    return_pickup_city: str | Unset = UNSET
    return_pickup_state: str | Unset = UNSET
    return_pickup_country: str | Unset = UNSET
    return_pickup_pincode: str | Unset = UNSET
    refund_mode: str | Unset = UNSET
    return_reason: int | Unset = UNSET
    return_warehouse_id: int | Unset = UNSET
    data: list[UpdateReturnOrderBodyDataItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_return_order_body_data_item import UpdateReturnOrderBodyDataItem # noqa: PLC0415
        from ..models.update_return_order_body_franchisee_seller import UpdateReturnOrderBodyFranchiseeSeller # noqa: PLC0415
        from ..models.update_return_order_body_international_meta import UpdateReturnOrderBodyInternationalMeta # noqa: PLC0415
        from ..models.update_return_order_body_product_hsn_item import UpdateReturnOrderBodyProductHsnItem # noqa: PLC0415
        order_id = self.order_id

        action = []
        for action_item_data in self.action:
            action_item: str = action_item_data
            action.append(action_item)



        payment_method = self.payment_method

        pickup_location = self.pickup_location

        shipping_address = self.shipping_address

        shipping_address_2 = self.shipping_address_2

        shipping_customer_name = self.shipping_customer_name

        shipping_phone = self.shipping_phone

        shipping_isd_code = self.shipping_isd_code

        shipping_city = self.shipping_city

        shipping_state = self.shipping_state

        shipping_country = self.shipping_country

        shipping_pincode = self.shipping_pincode

        shipping_email = self.shipping_email

        billing_alt_phone = self.billing_alt_phone

        company_name = self.company_name

        customer_gstin = self.customer_gstin

        isd_code = self.isd_code

        latitude = self.latitude

        longitude = self.longitude

        length = self.length

        breadth = self.breadth

        height = self.height

        weight = self.weight

        edit_data = self.edit_data

        product_hsn: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_hsn, Unset):
            product_hsn = []
            for product_hsn_item_data in self.product_hsn:
                product_hsn_item = product_hsn_item_data.to_dict()
                product_hsn.append(product_hsn_item)



        discount = self.discount

        other_charges = self.other_charges

        other_discount = self.other_discount

        giftwrap_charges = self.giftwrap_charges

        shipping_charges = self.shipping_charges

        total = self.total

        net_total = self.net_total

        is_allopathic = self.is_allopathic

        terms_of_invoice = self.terms_of_invoice

        igst_payment_status = self.igst_payment_status

        ioss = self.ioss

        eori = self.eori

        tax_id = self.tax_id

        lut_number = self.lut_number

        abn_number = self.abn_number

        swiss_vat = self.swiss_vat

        vat_number = self.vat_number

        voec = self.voec

        enable_sr_ioss = self.enable_sr_ioss

        enable_sr_eori = self.enable_sr_eori

        mies: str | Unset = UNSET
        if not isinstance(self.mies, Unset):
            mies = self.mies


        commodity: str | Unset = UNSET
        if not isinstance(self.commodity, Unset):
            commodity = self.commodity


        purpose_of_shipment = self.purpose_of_shipment

        channel_invoice_no = self.channel_invoice_no

        channel_invoice_date = self.channel_invoice_date

        is_revenue_assured_opt = self.is_revenue_assured_opt

        custom_clearance_mode = self.custom_clearance_mode

        is_self_drop = self.is_self_drop

        is_palletisation = self.is_palletisation

        international_meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.international_meta, Unset):
            international_meta = self.international_meta.to_dict()

        franchisee_seller: dict[str, Any] | Unset = UNSET
        if not isinstance(self.franchisee_seller, Unset):
            franchisee_seller = self.franchisee_seller.to_dict()

        return_pickup_address = self.return_pickup_address

        return_pickup_address_2 = self.return_pickup_address_2

        return_pickup_customer_name = self.return_pickup_customer_name

        return_pickup_phone = self.return_pickup_phone

        return_pickup_email = self.return_pickup_email

        return_pickup_city = self.return_pickup_city

        return_pickup_state = self.return_pickup_state

        return_pickup_country = self.return_pickup_country

        return_pickup_pincode = self.return_pickup_pincode

        refund_mode = self.refund_mode

        return_reason = self.return_reason

        return_warehouse_id = self.return_warehouse_id

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "order_id": order_id,
            "action": action,
        })
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if shipping_address is not UNSET:
            field_dict["shipping_address"] = shipping_address
        if shipping_address_2 is not UNSET:
            field_dict["shipping_address_2"] = shipping_address_2
        if shipping_customer_name is not UNSET:
            field_dict["shipping_customer_name"] = shipping_customer_name
        if shipping_phone is not UNSET:
            field_dict["shipping_phone"] = shipping_phone
        if shipping_isd_code is not UNSET:
            field_dict["shipping_isd_code"] = shipping_isd_code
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
        if billing_alt_phone is not UNSET:
            field_dict["billing_alt_phone"] = billing_alt_phone
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if customer_gstin is not UNSET:
            field_dict["customer_gstin"] = customer_gstin
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if length is not UNSET:
            field_dict["length"] = length
        if breadth is not UNSET:
            field_dict["breadth"] = breadth
        if height is not UNSET:
            field_dict["height"] = height
        if weight is not UNSET:
            field_dict["weight"] = weight
        if edit_data is not UNSET:
            field_dict["edit_data"] = edit_data
        if product_hsn is not UNSET:
            field_dict["product_hsn"] = product_hsn
        if discount is not UNSET:
            field_dict["discount"] = discount
        if other_charges is not UNSET:
            field_dict["other_charges"] = other_charges
        if other_discount is not UNSET:
            field_dict["other_discount"] = other_discount
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if shipping_charges is not UNSET:
            field_dict["shipping_charges"] = shipping_charges
        if total is not UNSET:
            field_dict["total"] = total
        if net_total is not UNSET:
            field_dict["net_total"] = net_total
        if is_allopathic is not UNSET:
            field_dict["is_allopathic"] = is_allopathic
        if terms_of_invoice is not UNSET:
            field_dict["Terms_Of_Invoice"] = terms_of_invoice
        if igst_payment_status is not UNSET:
            field_dict["igstPaymentStatus"] = igst_payment_status
        if ioss is not UNSET:
            field_dict["ioss"] = ioss
        if eori is not UNSET:
            field_dict["eori"] = eori
        if tax_id is not UNSET:
            field_dict["tax_id"] = tax_id
        if lut_number is not UNSET:
            field_dict["lut_number"] = lut_number
        if abn_number is not UNSET:
            field_dict["abn_number"] = abn_number
        if swiss_vat is not UNSET:
            field_dict["swiss_vat"] = swiss_vat
        if vat_number is not UNSET:
            field_dict["vat_number"] = vat_number
        if voec is not UNSET:
            field_dict["voec"] = voec
        if enable_sr_ioss is not UNSET:
            field_dict["enable_sr_ioss"] = enable_sr_ioss
        if enable_sr_eori is not UNSET:
            field_dict["enable_sr_eori"] = enable_sr_eori
        if mies is not UNSET:
            field_dict["mies"] = mies
        if commodity is not UNSET:
            field_dict["commodity"] = commodity
        if purpose_of_shipment is not UNSET:
            field_dict["purpose_of_shipment"] = purpose_of_shipment
        if channel_invoice_no is not UNSET:
            field_dict["channel_invoice_no"] = channel_invoice_no
        if channel_invoice_date is not UNSET:
            field_dict["channel_invoice_date"] = channel_invoice_date
        if is_revenue_assured_opt is not UNSET:
            field_dict["is_revenue_assured_opt"] = is_revenue_assured_opt
        if custom_clearance_mode is not UNSET:
            field_dict["custom_clearance_mode"] = custom_clearance_mode
        if is_self_drop is not UNSET:
            field_dict["is_self_drop"] = is_self_drop
        if is_palletisation is not UNSET:
            field_dict["is_palletisation"] = is_palletisation
        if international_meta is not UNSET:
            field_dict["international_meta"] = international_meta
        if franchisee_seller is not UNSET:
            field_dict["franchisee_seller"] = franchisee_seller
        if return_pickup_address is not UNSET:
            field_dict["return_pickup_address"] = return_pickup_address
        if return_pickup_address_2 is not UNSET:
            field_dict["return_pickup_address_2"] = return_pickup_address_2
        if return_pickup_customer_name is not UNSET:
            field_dict["return_pickup_customer_name"] = return_pickup_customer_name
        if return_pickup_phone is not UNSET:
            field_dict["return_pickup_phone"] = return_pickup_phone
        if return_pickup_email is not UNSET:
            field_dict["return_pickup_email"] = return_pickup_email
        if return_pickup_city is not UNSET:
            field_dict["return_pickup_city"] = return_pickup_city
        if return_pickup_state is not UNSET:
            field_dict["return_pickup_state"] = return_pickup_state
        if return_pickup_country is not UNSET:
            field_dict["return_pickup_country"] = return_pickup_country
        if return_pickup_pincode is not UNSET:
            field_dict["return_pickup_pincode"] = return_pickup_pincode
        if refund_mode is not UNSET:
            field_dict["refund_mode"] = refund_mode
        if return_reason is not UNSET:
            field_dict["return_reason"] = return_reason
        if return_warehouse_id is not UNSET:
            field_dict["return_warehouse_id"] = return_warehouse_id
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_return_order_body_data_item import UpdateReturnOrderBodyDataItem # noqa: PLC0415
        from ..models.update_return_order_body_franchisee_seller import UpdateReturnOrderBodyFranchiseeSeller # noqa: PLC0415
        from ..models.update_return_order_body_international_meta import UpdateReturnOrderBodyInternationalMeta # noqa: PLC0415
        from ..models.update_return_order_body_product_hsn_item import UpdateReturnOrderBodyProductHsnItem # noqa: PLC0415
        d = dict(src_dict)
        order_id = d.pop("order_id")

        action = []
        _action = d.pop("action")
        for action_item_data in (_action):
            action_item = check_update_return_order_body_action_item(action_item_data)



            action.append(action_item)


        payment_method = d.pop("payment_method", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        shipping_address = d.pop("shipping_address", UNSET)

        shipping_address_2 = d.pop("shipping_address_2", UNSET)

        shipping_customer_name = d.pop("shipping_customer_name", UNSET)

        shipping_phone = d.pop("shipping_phone", UNSET)

        shipping_isd_code = d.pop("shipping_isd_code", UNSET)

        shipping_city = d.pop("shipping_city", UNSET)

        shipping_state = d.pop("shipping_state", UNSET)

        shipping_country = d.pop("shipping_country", UNSET)

        shipping_pincode = d.pop("shipping_pincode", UNSET)

        shipping_email = d.pop("shipping_email", UNSET)

        billing_alt_phone = d.pop("billing_alt_phone", UNSET)

        company_name = d.pop("company_name", UNSET)

        customer_gstin = d.pop("customer_gstin", UNSET)

        isd_code = d.pop("isd_code", UNSET)

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        length = d.pop("length", UNSET)

        breadth = d.pop("breadth", UNSET)

        height = d.pop("height", UNSET)

        weight = d.pop("weight", UNSET)

        edit_data = d.pop("edit_data", UNSET)

        _product_hsn = d.pop("product_hsn", UNSET)
        product_hsn: list[UpdateReturnOrderBodyProductHsnItem] | Unset = UNSET
        if _product_hsn is not UNSET:
            product_hsn = []
            for product_hsn_item_data in _product_hsn:
                product_hsn_item = UpdateReturnOrderBodyProductHsnItem.from_dict(product_hsn_item_data)



                product_hsn.append(product_hsn_item)


        discount = d.pop("discount", UNSET)

        other_charges = d.pop("other_charges", UNSET)

        other_discount = d.pop("other_discount", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        shipping_charges = d.pop("shipping_charges", UNSET)

        total = d.pop("total", UNSET)

        net_total = d.pop("net_total", UNSET)

        is_allopathic = d.pop("is_allopathic", UNSET)

        terms_of_invoice = d.pop("Terms_Of_Invoice", UNSET)

        igst_payment_status = d.pop("igstPaymentStatus", UNSET)

        ioss = d.pop("ioss", UNSET)

        eori = d.pop("eori", UNSET)

        tax_id = d.pop("tax_id", UNSET)

        lut_number = d.pop("lut_number", UNSET)

        abn_number = d.pop("abn_number", UNSET)

        swiss_vat = d.pop("swiss_vat", UNSET)

        vat_number = d.pop("vat_number", UNSET)

        voec = d.pop("voec", UNSET)

        enable_sr_ioss = d.pop("enable_sr_ioss", UNSET)

        enable_sr_eori = d.pop("enable_sr_eori", UNSET)

        _mies = d.pop("mies", UNSET)
        mies: UpdateReturnOrderBodyMies | Unset
        if isinstance(_mies,  Unset):
            mies = UNSET
        else:
            mies = check_update_return_order_body_mies(_mies)




        _commodity = d.pop("commodity", UNSET)
        commodity: UpdateReturnOrderBodyCommodity | Unset
        if isinstance(_commodity,  Unset):
            commodity = UNSET
        else:
            commodity = check_update_return_order_body_commodity(_commodity)




        purpose_of_shipment = d.pop("purpose_of_shipment", UNSET)

        channel_invoice_no = d.pop("channel_invoice_no", UNSET)

        channel_invoice_date = d.pop("channel_invoice_date", UNSET)

        is_revenue_assured_opt = d.pop("is_revenue_assured_opt", UNSET)

        custom_clearance_mode = d.pop("custom_clearance_mode", UNSET)

        is_self_drop = d.pop("is_self_drop", UNSET)

        is_palletisation = d.pop("is_palletisation", UNSET)

        _international_meta = d.pop("international_meta", UNSET)
        international_meta: UpdateReturnOrderBodyInternationalMeta | Unset
        if isinstance(_international_meta,  Unset):
            international_meta = UNSET
        else:
            international_meta = UpdateReturnOrderBodyInternationalMeta.from_dict(_international_meta)




        _franchisee_seller = d.pop("franchisee_seller", UNSET)
        franchisee_seller: UpdateReturnOrderBodyFranchiseeSeller | Unset
        if isinstance(_franchisee_seller,  Unset):
            franchisee_seller = UNSET
        else:
            franchisee_seller = UpdateReturnOrderBodyFranchiseeSeller.from_dict(_franchisee_seller)




        return_pickup_address = d.pop("return_pickup_address", UNSET)

        return_pickup_address_2 = d.pop("return_pickup_address_2", UNSET)

        return_pickup_customer_name = d.pop("return_pickup_customer_name", UNSET)

        return_pickup_phone = d.pop("return_pickup_phone", UNSET)

        return_pickup_email = d.pop("return_pickup_email", UNSET)

        return_pickup_city = d.pop("return_pickup_city", UNSET)

        return_pickup_state = d.pop("return_pickup_state", UNSET)

        return_pickup_country = d.pop("return_pickup_country", UNSET)

        return_pickup_pincode = d.pop("return_pickup_pincode", UNSET)

        refund_mode = d.pop("refund_mode", UNSET)

        return_reason = d.pop("return_reason", UNSET)

        return_warehouse_id = d.pop("return_warehouse_id", UNSET)

        _data = d.pop("data", UNSET)
        data: list[UpdateReturnOrderBodyDataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = UpdateReturnOrderBodyDataItem.from_dict(data_item_data)



                data.append(data_item)


        update_return_order_body = cls(
            order_id=order_id,
            action=action,
            payment_method=payment_method,
            pickup_location=pickup_location,
            shipping_address=shipping_address,
            shipping_address_2=shipping_address_2,
            shipping_customer_name=shipping_customer_name,
            shipping_phone=shipping_phone,
            shipping_isd_code=shipping_isd_code,
            shipping_city=shipping_city,
            shipping_state=shipping_state,
            shipping_country=shipping_country,
            shipping_pincode=shipping_pincode,
            shipping_email=shipping_email,
            billing_alt_phone=billing_alt_phone,
            company_name=company_name,
            customer_gstin=customer_gstin,
            isd_code=isd_code,
            latitude=latitude,
            longitude=longitude,
            length=length,
            breadth=breadth,
            height=height,
            weight=weight,
            edit_data=edit_data,
            product_hsn=product_hsn,
            discount=discount,
            other_charges=other_charges,
            other_discount=other_discount,
            giftwrap_charges=giftwrap_charges,
            shipping_charges=shipping_charges,
            total=total,
            net_total=net_total,
            is_allopathic=is_allopathic,
            terms_of_invoice=terms_of_invoice,
            igst_payment_status=igst_payment_status,
            ioss=ioss,
            eori=eori,
            tax_id=tax_id,
            lut_number=lut_number,
            abn_number=abn_number,
            swiss_vat=swiss_vat,
            vat_number=vat_number,
            voec=voec,
            enable_sr_ioss=enable_sr_ioss,
            enable_sr_eori=enable_sr_eori,
            mies=mies,
            commodity=commodity,
            purpose_of_shipment=purpose_of_shipment,
            channel_invoice_no=channel_invoice_no,
            channel_invoice_date=channel_invoice_date,
            is_revenue_assured_opt=is_revenue_assured_opt,
            custom_clearance_mode=custom_clearance_mode,
            is_self_drop=is_self_drop,
            is_palletisation=is_palletisation,
            international_meta=international_meta,
            franchisee_seller=franchisee_seller,
            return_pickup_address=return_pickup_address,
            return_pickup_address_2=return_pickup_address_2,
            return_pickup_customer_name=return_pickup_customer_name,
            return_pickup_phone=return_pickup_phone,
            return_pickup_email=return_pickup_email,
            return_pickup_city=return_pickup_city,
            return_pickup_state=return_pickup_state,
            return_pickup_country=return_pickup_country,
            return_pickup_pincode=return_pickup_pincode,
            refund_mode=refund_mode,
            return_reason=return_reason,
            return_warehouse_id=return_warehouse_id,
            data=data,
        )


        update_return_order_body.additional_properties = d
        return update_return_order_body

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
