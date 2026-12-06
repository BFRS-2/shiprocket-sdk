from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.order_awb_data import OrderAwbData
  from ..models.order_awd_etds import OrderAwdEtds
  from ..models.order_cpsc_compliance_type_0 import OrderCpscComplianceType0
  from ..models.order_engage_type_0 import OrderEngageType0
  from ..models.order_exc_data import OrderExcData
  from ..models.order_extra_info import OrderExtraInfo
  from ..models.order_franchisee_seller import OrderFranchiseeSeller
  from ..models.order_international_meta import OrderInternationalMeta
  from ..models.order_line import OrderLine
  from ..models.order_order_insurance import OrderOrderInsurance
  from ..models.order_others import OrderOthers
  from ..models.order_pickup_address_type_0 import OrderPickupAddressType0
  from ..models.order_product_qc_item import OrderProductQcItem
  from ..models.order_quick_pick import OrderQuickPick
  from ..models.order_refund_detail import OrderRefundDetail
  from ..models.order_return_pickup_data import OrderReturnPickupData
  from ..models.order_rxp import OrderRxp
  from ..models.order_seller_request_type_0 import OrderSellerRequestType0
  from ..models.order_shipment import OrderShipment
  from ..models.order_symbo_details import OrderSymboDetails
  from ..models.order_transliterated_fields import OrderTransliteratedFields





T = TypeVar("T", bound="Order")



@_attrs_define
class Order:
    """ 
        Attributes:
            id (int | Unset): Order id.
            channel_id (int | Unset):
            channel_name (str | Unset):
            base_channel_code (str | Unset):
            is_international (int | Unset):
            is_document (int | Unset):
            channel_order_id (str | Unset): Channel order id; suffixed with _N for duplicate (split) orders.
            customer_name (str | Unset): Buyer's name.
            customer_email (str | Unset):
            customer_phone (str | Unset):
            customer_address (str | Unset):
            customer_address_2 (None | str | Unset):
            customer_city (str | Unset):
            customer_state (str | Unset):
            customer_pincode (str | Unset):
            customer_country (str | Unset):
            pickup_code (str | Unset): Pickup address pin code.
            pickup_location (str | Unset):
            pickup_location_id (int | Unset):
            pickup_id (str | Unset):
            ship_type (str | Unset):
            courier_mode (str | Unset):
            currency (str | Unset):
            country_code (int | Unset):
            exchange_rate_usd (float | Unset):
            exchange_rate_inr (float | Unset):
            state_code (int | Unset):
            payment_status (str | Unset):
            delivery_code (str | Unset):
            total (str | Unset):
            total_inr (str | Unset):
            total_usd (str | Unset):
            net_total (str | Unset):
            other_charges (str | Unset):
            other_discounts (str | Unset):
            giftwrap_charges (str | Unset):
            expedited (int | Unset):
            sla (str | Unset):
            cod (int | Unset):
            tax (str | Unset):
            total_kerala_cess (str | Unset):
            discount (str | Unset):
            status (str | Unset): Human-readable order status, e.g. READY TO SHIP.
            sub_status (None | str | Unset):
            status_code (int | Unset):
            master_status (str | Unset):
            payment_method (str | Unset):
            purpose_of_shipment (str | Unset):
            channel_created_at (str | Unset):
            created_at (str | Unset):
            order_date (str | Unset):
            updated_at (str | Unset):
            products (list[OrderLine] | Unset):
            invoice_no (str | Unset):
            shipments (OrderShipment | Unset): Primary shipment for the order.
            awb_data (OrderAwbData | Unset):
            order_insurance (OrderOrderInsurance | Unset):
            return_pickup_data (OrderReturnPickupData | Unset):
            company_logo (None | str | Unset):
            allow_return (bool | Unset):
            is_return (int | Unset):
            is_incomplete (int | Unset):
            errors (list[Any] | None | Unset):
            payment_code (None | str | Unset):
            coupon_is_visible (bool | Unset):
            coupons (list[Any] | Unset):
            billing_city (str | Unset):
            billing_name (str | Unset):
            billing_email (str | Unset):
            billing_phone (str | Unset):
            billing_alternate_phone (str | Unset):
            billing_state_name (str | Unset):
            billing_address (str | Unset):
            billing_country_name (str | Unset):
            billing_pincode (str | Unset):
            billing_address_2 (str | Unset):
            billing_mobile_country_code (str | Unset):
            isd_code (str | Unset):
            billing_state_id (str | Unset):
            billing_country_id (str | Unset):
            freight_description (str | Unset):
            reseller_name (str | Unset):
            shipping_is_billing (int | Unset):
            company_name (str | Unset):
            shipping_title (str | Unset):
            allow_channel_order_sync (bool | Unset):
            uib_tooltip_text (str | Unset):
            api_order_id (str | Unset):
            allow_multiship (int | Unset):
            other_sub_orders (list[Any] | Unset):
            others (OrderOthers | Unset):
            is_order_verified (int | Unset):
            extra_info (OrderExtraInfo | Unset): Additional details saved with the order; the literal string "N/A" when
                there are none.
            dup (int | Unset):
            is_blackbox_seller (bool | Unset):
            shipping_method (str | Unset):
            refund_detail (OrderRefundDetail | Unset):
            pickup_address (list[Any] | OrderPickupAddressType0 | Unset):
            eway_bill_number (str | Unset):
            eway_bill_url (str | Unset):
            eway_required (bool | Unset):
            irn_no (str | Unset):
            engage (None | OrderEngageType0 | Unset):
            seller_can_edit (bool | Unset):
            seller_can_cancell (bool | Unset):
            is_post_ship_status (bool | Unset):
            order_tag (list[str] | Unset):
            qc_status (str | Unset):
            qc_reason (None | str | Unset):
            qc_image (list[Any] | Unset):
            product_qc (list[OrderProductQcItem] | Unset): Quality-check details of the products on the order, when quality
                check is enabled for your account.
            seller_request (None | OrderSellerRequestType0 | Unset):
            change_payment_mode (bool | Unset):
            etd_date (None | str | Unset):
            out_for_delivery_date (None | str | Unset):
            delivered_date (None | str | Unset):
            remittance_date (None | str | Unset):
            remittance_utr (None | str | Unset):
            remittance_status (None | str | Unset):
            insurance_excluded (bool | Unset):
            can_edit_dimension (bool | Unset):
            last_mile_awb (None | str | Unset):
            show_last_mile_label_download (int | Unset):
            last_mile_awb_track_url (None | str | Unset):
            last_mile_courier_name (None | str | Unset):
            rto_risk (str | Unset):
            address_risk (str | Unset):
            order_risk (str | Unset):
            address_score (str | Unset):
            address_category (str | Unset):
            rto_show (bool | Unset):
            cod_charges (str | Unset):
            cod_recieved_hover_text (str | Unset):
            invoice_date (str | Unset):
            document_status (int | Unset):
            international_b2b (str | Unset):
            international_order_type (str | Unset):
            is_order_custom (str | Unset):
            fba_order (str | Unset):
            custom_clearance_mode (str | Unset):
            cpsc_compliance (None | OrderCpscComplianceType0 | Unset):
            quick_pickup_address_id (int | None | Unset):
            quick_delivery_address_ids (list[str] | None | Unset):
            quick_delivery_pickup_address_id (int | None | Unset):
            quick_pickup_address_type (None | str | Unset):
            quick_delivery_address_type (None | str | Unset):
            package_list (list[Any] | Unset):
            sr_tags (list[Any] | Unset):
            transliterated_fields (OrderTransliteratedFields | Unset):
            international_order_tag (list[Any] | Unset):
            on_hold_reason (list[Any] | Unset):
            on_hold_documents (list[Any] | Unset):
            on_hold_custom_query (list[Any] | Unset):
            courier_qc_image (list[Any] | Unset):
            shipping_bill (str | Unset):
            quick_pick (OrderQuickPick | Unset):
            shipping_bill_number (str | Unset):
            comment (str | Unset):
            exc_data (OrderExcData | Unset): Trade-in (exchange offer) details for the order: exchange type, service number,
                price, bumped-up value, sweetener and requote. Always present; an empty list when the order has no trade-in.
            awb_info_portals (list[Any] | Unset):
            omuni2_enabled (bool | Unset):
            is_multi_drop (bool | Unset):
            drops (list[Any] | Unset):
            awd_etds (OrderAwdEtds | Unset):
            is_via_indiapost_courier (bool | Unset):
            promise_courier_id (int | None | Unset):
            ebay_channel_id (int | None | Unset):
            is_passthrough (bool | Unset):
            is_allopathic (bool | Unset):
            international_meta (OrderInternationalMeta | Unset):
            franchisee_seller (OrderFranchiseeSeller | Unset):
            rxp (OrderRxp | Unset):
            assigned_under_stress (bool | Unset):
            currently_under_stressed (bool | Unset):
            shipsure_intelligence_eligible (bool | Unset): Whether the order is eligible for shipment insurance
                intelligence.
            symbo_details (OrderSymboDetails | Unset):
            cluster_code (Any | Unset): Delivery cluster code of the destination.
     """

    id: int | Unset = UNSET
    channel_id: int | Unset = UNSET
    channel_name: str | Unset = UNSET
    base_channel_code: str | Unset = UNSET
    is_international: int | Unset = UNSET
    is_document: int | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    customer_name: str | Unset = UNSET
    customer_email: str | Unset = UNSET
    customer_phone: str | Unset = UNSET
    customer_address: str | Unset = UNSET
    customer_address_2: None | str | Unset = UNSET
    customer_city: str | Unset = UNSET
    customer_state: str | Unset = UNSET
    customer_pincode: str | Unset = UNSET
    customer_country: str | Unset = UNSET
    pickup_code: str | Unset = UNSET
    pickup_location: str | Unset = UNSET
    pickup_location_id: int | Unset = UNSET
    pickup_id: str | Unset = UNSET
    ship_type: str | Unset = UNSET
    courier_mode: str | Unset = UNSET
    currency: str | Unset = UNSET
    country_code: int | Unset = UNSET
    exchange_rate_usd: float | Unset = UNSET
    exchange_rate_inr: float | Unset = UNSET
    state_code: int | Unset = UNSET
    payment_status: str | Unset = UNSET
    delivery_code: str | Unset = UNSET
    total: str | Unset = UNSET
    total_inr: str | Unset = UNSET
    total_usd: str | Unset = UNSET
    net_total: str | Unset = UNSET
    other_charges: str | Unset = UNSET
    other_discounts: str | Unset = UNSET
    giftwrap_charges: str | Unset = UNSET
    expedited: int | Unset = UNSET
    sla: str | Unset = UNSET
    cod: int | Unset = UNSET
    tax: str | Unset = UNSET
    total_kerala_cess: str | Unset = UNSET
    discount: str | Unset = UNSET
    status: str | Unset = UNSET
    sub_status: None | str | Unset = UNSET
    status_code: int | Unset = UNSET
    master_status: str | Unset = UNSET
    payment_method: str | Unset = UNSET
    purpose_of_shipment: str | Unset = UNSET
    channel_created_at: str | Unset = UNSET
    created_at: str | Unset = UNSET
    order_date: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    products: list[OrderLine] | Unset = UNSET
    invoice_no: str | Unset = UNSET
    shipments: OrderShipment | Unset = UNSET
    awb_data: OrderAwbData | Unset = UNSET
    order_insurance: OrderOrderInsurance | Unset = UNSET
    return_pickup_data: OrderReturnPickupData | Unset = UNSET
    company_logo: None | str | Unset = UNSET
    allow_return: bool | Unset = UNSET
    is_return: int | Unset = UNSET
    is_incomplete: int | Unset = UNSET
    errors: list[Any] | None | Unset = UNSET
    payment_code: None | str | Unset = UNSET
    coupon_is_visible: bool | Unset = UNSET
    coupons: list[Any] | Unset = UNSET
    billing_city: str | Unset = UNSET
    billing_name: str | Unset = UNSET
    billing_email: str | Unset = UNSET
    billing_phone: str | Unset = UNSET
    billing_alternate_phone: str | Unset = UNSET
    billing_state_name: str | Unset = UNSET
    billing_address: str | Unset = UNSET
    billing_country_name: str | Unset = UNSET
    billing_pincode: str | Unset = UNSET
    billing_address_2: str | Unset = UNSET
    billing_mobile_country_code: str | Unset = UNSET
    isd_code: str | Unset = UNSET
    billing_state_id: str | Unset = UNSET
    billing_country_id: str | Unset = UNSET
    freight_description: str | Unset = UNSET
    reseller_name: str | Unset = UNSET
    shipping_is_billing: int | Unset = UNSET
    company_name: str | Unset = UNSET
    shipping_title: str | Unset = UNSET
    allow_channel_order_sync: bool | Unset = UNSET
    uib_tooltip_text: str | Unset = UNSET
    api_order_id: str | Unset = UNSET
    allow_multiship: int | Unset = UNSET
    other_sub_orders: list[Any] | Unset = UNSET
    others: OrderOthers | Unset = UNSET
    is_order_verified: int | Unset = UNSET
    extra_info: OrderExtraInfo | Unset = UNSET
    dup: int | Unset = UNSET
    is_blackbox_seller: bool | Unset = UNSET
    shipping_method: str | Unset = UNSET
    refund_detail: OrderRefundDetail | Unset = UNSET
    pickup_address: list[Any] | OrderPickupAddressType0 | Unset = UNSET
    eway_bill_number: str | Unset = UNSET
    eway_bill_url: str | Unset = UNSET
    eway_required: bool | Unset = UNSET
    irn_no: str | Unset = UNSET
    engage: None | OrderEngageType0 | Unset = UNSET
    seller_can_edit: bool | Unset = UNSET
    seller_can_cancell: bool | Unset = UNSET
    is_post_ship_status: bool | Unset = UNSET
    order_tag: list[str] | Unset = UNSET
    qc_status: str | Unset = UNSET
    qc_reason: None | str | Unset = UNSET
    qc_image: list[Any] | Unset = UNSET
    product_qc: list[OrderProductQcItem] | Unset = UNSET
    seller_request: None | OrderSellerRequestType0 | Unset = UNSET
    change_payment_mode: bool | Unset = UNSET
    etd_date: None | str | Unset = UNSET
    out_for_delivery_date: None | str | Unset = UNSET
    delivered_date: None | str | Unset = UNSET
    remittance_date: None | str | Unset = UNSET
    remittance_utr: None | str | Unset = UNSET
    remittance_status: None | str | Unset = UNSET
    insurance_excluded: bool | Unset = UNSET
    can_edit_dimension: bool | Unset = UNSET
    last_mile_awb: None | str | Unset = UNSET
    show_last_mile_label_download: int | Unset = UNSET
    last_mile_awb_track_url: None | str | Unset = UNSET
    last_mile_courier_name: None | str | Unset = UNSET
    rto_risk: str | Unset = UNSET
    address_risk: str | Unset = UNSET
    order_risk: str | Unset = UNSET
    address_score: str | Unset = UNSET
    address_category: str | Unset = UNSET
    rto_show: bool | Unset = UNSET
    cod_charges: str | Unset = UNSET
    cod_recieved_hover_text: str | Unset = UNSET
    invoice_date: str | Unset = UNSET
    document_status: int | Unset = UNSET
    international_b2b: str | Unset = UNSET
    international_order_type: str | Unset = UNSET
    is_order_custom: str | Unset = UNSET
    fba_order: str | Unset = UNSET
    custom_clearance_mode: str | Unset = UNSET
    cpsc_compliance: None | OrderCpscComplianceType0 | Unset = UNSET
    quick_pickup_address_id: int | None | Unset = UNSET
    quick_delivery_address_ids: list[str] | None | Unset = UNSET
    quick_delivery_pickup_address_id: int | None | Unset = UNSET
    quick_pickup_address_type: None | str | Unset = UNSET
    quick_delivery_address_type: None | str | Unset = UNSET
    package_list: list[Any] | Unset = UNSET
    sr_tags: list[Any] | Unset = UNSET
    transliterated_fields: OrderTransliteratedFields | Unset = UNSET
    international_order_tag: list[Any] | Unset = UNSET
    on_hold_reason: list[Any] | Unset = UNSET
    on_hold_documents: list[Any] | Unset = UNSET
    on_hold_custom_query: list[Any] | Unset = UNSET
    courier_qc_image: list[Any] | Unset = UNSET
    shipping_bill: str | Unset = UNSET
    quick_pick: OrderQuickPick | Unset = UNSET
    shipping_bill_number: str | Unset = UNSET
    comment: str | Unset = UNSET
    exc_data: OrderExcData | Unset = UNSET
    awb_info_portals: list[Any] | Unset = UNSET
    omuni2_enabled: bool | Unset = UNSET
    is_multi_drop: bool | Unset = UNSET
    drops: list[Any] | Unset = UNSET
    awd_etds: OrderAwdEtds | Unset = UNSET
    is_via_indiapost_courier: bool | Unset = UNSET
    promise_courier_id: int | None | Unset = UNSET
    ebay_channel_id: int | None | Unset = UNSET
    is_passthrough: bool | Unset = UNSET
    is_allopathic: bool | Unset = UNSET
    international_meta: OrderInternationalMeta | Unset = UNSET
    franchisee_seller: OrderFranchiseeSeller | Unset = UNSET
    rxp: OrderRxp | Unset = UNSET
    assigned_under_stress: bool | Unset = UNSET
    currently_under_stressed: bool | Unset = UNSET
    shipsure_intelligence_eligible: bool | Unset = UNSET
    symbo_details: OrderSymboDetails | Unset = UNSET
    cluster_code: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_awb_data import OrderAwbData # noqa: PLC0415
        from ..models.order_awd_etds import OrderAwdEtds # noqa: PLC0415
        from ..models.order_cpsc_compliance_type_0 import OrderCpscComplianceType0 # noqa: PLC0415
        from ..models.order_engage_type_0 import OrderEngageType0 # noqa: PLC0415
        from ..models.order_exc_data import OrderExcData # noqa: PLC0415
        from ..models.order_extra_info import OrderExtraInfo # noqa: PLC0415
        from ..models.order_franchisee_seller import OrderFranchiseeSeller # noqa: PLC0415
        from ..models.order_international_meta import OrderInternationalMeta # noqa: PLC0415
        from ..models.order_line import OrderLine # noqa: PLC0415
        from ..models.order_order_insurance import OrderOrderInsurance # noqa: PLC0415
        from ..models.order_others import OrderOthers # noqa: PLC0415
        from ..models.order_pickup_address_type_0 import OrderPickupAddressType0 # noqa: PLC0415
        from ..models.order_product_qc_item import OrderProductQcItem # noqa: PLC0415
        from ..models.order_quick_pick import OrderQuickPick # noqa: PLC0415
        from ..models.order_refund_detail import OrderRefundDetail # noqa: PLC0415
        from ..models.order_return_pickup_data import OrderReturnPickupData # noqa: PLC0415
        from ..models.order_rxp import OrderRxp # noqa: PLC0415
        from ..models.order_seller_request_type_0 import OrderSellerRequestType0 # noqa: PLC0415
        from ..models.order_shipment import OrderShipment # noqa: PLC0415
        from ..models.order_symbo_details import OrderSymboDetails # noqa: PLC0415
        from ..models.order_transliterated_fields import OrderTransliteratedFields # noqa: PLC0415
        id = self.id

        channel_id = self.channel_id

        channel_name = self.channel_name

        base_channel_code = self.base_channel_code

        is_international = self.is_international

        is_document = self.is_document

        channel_order_id = self.channel_order_id

        customer_name = self.customer_name

        customer_email = self.customer_email

        customer_phone = self.customer_phone

        customer_address = self.customer_address

        customer_address_2: None | str | Unset
        if isinstance(self.customer_address_2, Unset):
            customer_address_2 = UNSET
        else:
            customer_address_2 = self.customer_address_2

        customer_city = self.customer_city

        customer_state = self.customer_state

        customer_pincode = self.customer_pincode

        customer_country = self.customer_country

        pickup_code = self.pickup_code

        pickup_location = self.pickup_location

        pickup_location_id = self.pickup_location_id

        pickup_id = self.pickup_id

        ship_type = self.ship_type

        courier_mode = self.courier_mode

        currency = self.currency

        country_code = self.country_code

        exchange_rate_usd = self.exchange_rate_usd

        exchange_rate_inr = self.exchange_rate_inr

        state_code = self.state_code

        payment_status = self.payment_status

        delivery_code = self.delivery_code

        total = self.total

        total_inr = self.total_inr

        total_usd = self.total_usd

        net_total = self.net_total

        other_charges = self.other_charges

        other_discounts = self.other_discounts

        giftwrap_charges = self.giftwrap_charges

        expedited = self.expedited

        sla = self.sla

        cod = self.cod

        tax = self.tax

        total_kerala_cess = self.total_kerala_cess

        discount = self.discount

        status = self.status

        sub_status: None | str | Unset
        if isinstance(self.sub_status, Unset):
            sub_status = UNSET
        else:
            sub_status = self.sub_status

        status_code = self.status_code

        master_status = self.master_status

        payment_method = self.payment_method

        purpose_of_shipment = self.purpose_of_shipment

        channel_created_at = self.channel_created_at

        created_at = self.created_at

        order_date = self.order_date

        updated_at = self.updated_at

        products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = []
            for products_item_data in self.products:
                products_item = products_item_data.to_dict()
                products.append(products_item)



        invoice_no = self.invoice_no

        shipments: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipments, Unset):
            shipments = self.shipments.to_dict()

        awb_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.awb_data, Unset):
            awb_data = self.awb_data.to_dict()

        order_insurance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order_insurance, Unset):
            order_insurance = self.order_insurance.to_dict()

        return_pickup_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_pickup_data, Unset):
            return_pickup_data = self.return_pickup_data.to_dict()

        company_logo: None | str | Unset
        if isinstance(self.company_logo, Unset):
            company_logo = UNSET
        else:
            company_logo = self.company_logo

        allow_return = self.allow_return

        is_return = self.is_return

        is_incomplete = self.is_incomplete

        errors: list[Any] | None | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, list):
            errors = self.errors


        else:
            errors = self.errors

        payment_code: None | str | Unset
        if isinstance(self.payment_code, Unset):
            payment_code = UNSET
        else:
            payment_code = self.payment_code

        coupon_is_visible = self.coupon_is_visible

        coupons: list[Any] | Unset = UNSET
        if not isinstance(self.coupons, Unset):
            coupons = self.coupons



        billing_city = self.billing_city

        billing_name = self.billing_name

        billing_email = self.billing_email

        billing_phone = self.billing_phone

        billing_alternate_phone = self.billing_alternate_phone

        billing_state_name = self.billing_state_name

        billing_address = self.billing_address

        billing_country_name = self.billing_country_name

        billing_pincode = self.billing_pincode

        billing_address_2 = self.billing_address_2

        billing_mobile_country_code = self.billing_mobile_country_code

        isd_code = self.isd_code

        billing_state_id = self.billing_state_id

        billing_country_id = self.billing_country_id

        freight_description = self.freight_description

        reseller_name = self.reseller_name

        shipping_is_billing = self.shipping_is_billing

        company_name = self.company_name

        shipping_title = self.shipping_title

        allow_channel_order_sync = self.allow_channel_order_sync

        uib_tooltip_text = self.uib_tooltip_text

        api_order_id = self.api_order_id

        allow_multiship = self.allow_multiship

        other_sub_orders: list[Any] | Unset = UNSET
        if not isinstance(self.other_sub_orders, Unset):
            other_sub_orders = self.other_sub_orders



        others: dict[str, Any] | Unset = UNSET
        if not isinstance(self.others, Unset):
            others = self.others.to_dict()

        is_order_verified = self.is_order_verified

        extra_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extra_info, Unset):
            extra_info = self.extra_info.to_dict()

        dup = self.dup

        is_blackbox_seller = self.is_blackbox_seller

        shipping_method = self.shipping_method

        refund_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.refund_detail, Unset):
            refund_detail = self.refund_detail.to_dict()

        pickup_address: dict[str, Any] | list[Any] | Unset
        if isinstance(self.pickup_address, Unset):
            pickup_address = UNSET
        elif isinstance(self.pickup_address, OrderPickupAddressType0):
            pickup_address = self.pickup_address.to_dict()
        else:
            pickup_address = self.pickup_address




        eway_bill_number = self.eway_bill_number

        eway_bill_url = self.eway_bill_url

        eway_required = self.eway_required

        irn_no = self.irn_no

        engage: dict[str, Any] | None | Unset
        if isinstance(self.engage, Unset):
            engage = UNSET
        elif isinstance(self.engage, OrderEngageType0):
            engage = self.engage.to_dict()
        else:
            engage = self.engage

        seller_can_edit = self.seller_can_edit

        seller_can_cancell = self.seller_can_cancell

        is_post_ship_status = self.is_post_ship_status

        order_tag: list[str] | Unset = UNSET
        if not isinstance(self.order_tag, Unset):
            order_tag = self.order_tag



        qc_status = self.qc_status

        qc_reason: None | str | Unset
        if isinstance(self.qc_reason, Unset):
            qc_reason = UNSET
        else:
            qc_reason = self.qc_reason

        qc_image: list[Any] | Unset = UNSET
        if not isinstance(self.qc_image, Unset):
            qc_image = self.qc_image



        product_qc: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_qc, Unset):
            product_qc = []
            for product_qc_item_data in self.product_qc:
                product_qc_item = product_qc_item_data.to_dict()
                product_qc.append(product_qc_item)



        seller_request: dict[str, Any] | None | Unset
        if isinstance(self.seller_request, Unset):
            seller_request = UNSET
        elif isinstance(self.seller_request, OrderSellerRequestType0):
            seller_request = self.seller_request.to_dict()
        else:
            seller_request = self.seller_request

        change_payment_mode = self.change_payment_mode

        etd_date: None | str | Unset
        if isinstance(self.etd_date, Unset):
            etd_date = UNSET
        else:
            etd_date = self.etd_date

        out_for_delivery_date: None | str | Unset
        if isinstance(self.out_for_delivery_date, Unset):
            out_for_delivery_date = UNSET
        else:
            out_for_delivery_date = self.out_for_delivery_date

        delivered_date: None | str | Unset
        if isinstance(self.delivered_date, Unset):
            delivered_date = UNSET
        else:
            delivered_date = self.delivered_date

        remittance_date: None | str | Unset
        if isinstance(self.remittance_date, Unset):
            remittance_date = UNSET
        else:
            remittance_date = self.remittance_date

        remittance_utr: None | str | Unset
        if isinstance(self.remittance_utr, Unset):
            remittance_utr = UNSET
        else:
            remittance_utr = self.remittance_utr

        remittance_status: None | str | Unset
        if isinstance(self.remittance_status, Unset):
            remittance_status = UNSET
        else:
            remittance_status = self.remittance_status

        insurance_excluded = self.insurance_excluded

        can_edit_dimension = self.can_edit_dimension

        last_mile_awb: None | str | Unset
        if isinstance(self.last_mile_awb, Unset):
            last_mile_awb = UNSET
        else:
            last_mile_awb = self.last_mile_awb

        show_last_mile_label_download = self.show_last_mile_label_download

        last_mile_awb_track_url: None | str | Unset
        if isinstance(self.last_mile_awb_track_url, Unset):
            last_mile_awb_track_url = UNSET
        else:
            last_mile_awb_track_url = self.last_mile_awb_track_url

        last_mile_courier_name: None | str | Unset
        if isinstance(self.last_mile_courier_name, Unset):
            last_mile_courier_name = UNSET
        else:
            last_mile_courier_name = self.last_mile_courier_name

        rto_risk = self.rto_risk

        address_risk = self.address_risk

        order_risk = self.order_risk

        address_score = self.address_score

        address_category = self.address_category

        rto_show = self.rto_show

        cod_charges = self.cod_charges

        cod_recieved_hover_text = self.cod_recieved_hover_text

        invoice_date = self.invoice_date

        document_status = self.document_status

        international_b2b = self.international_b2b

        international_order_type = self.international_order_type

        is_order_custom = self.is_order_custom

        fba_order = self.fba_order

        custom_clearance_mode = self.custom_clearance_mode

        cpsc_compliance: dict[str, Any] | None | Unset
        if isinstance(self.cpsc_compliance, Unset):
            cpsc_compliance = UNSET
        elif isinstance(self.cpsc_compliance, OrderCpscComplianceType0):
            cpsc_compliance = self.cpsc_compliance.to_dict()
        else:
            cpsc_compliance = self.cpsc_compliance

        quick_pickup_address_id: int | None | Unset
        if isinstance(self.quick_pickup_address_id, Unset):
            quick_pickup_address_id = UNSET
        else:
            quick_pickup_address_id = self.quick_pickup_address_id

        quick_delivery_address_ids: list[str] | None | Unset
        if isinstance(self.quick_delivery_address_ids, Unset):
            quick_delivery_address_ids = UNSET
        elif isinstance(self.quick_delivery_address_ids, list):
            quick_delivery_address_ids = self.quick_delivery_address_ids


        else:
            quick_delivery_address_ids = self.quick_delivery_address_ids

        quick_delivery_pickup_address_id: int | None | Unset
        if isinstance(self.quick_delivery_pickup_address_id, Unset):
            quick_delivery_pickup_address_id = UNSET
        else:
            quick_delivery_pickup_address_id = self.quick_delivery_pickup_address_id

        quick_pickup_address_type: None | str | Unset
        if isinstance(self.quick_pickup_address_type, Unset):
            quick_pickup_address_type = UNSET
        else:
            quick_pickup_address_type = self.quick_pickup_address_type

        quick_delivery_address_type: None | str | Unset
        if isinstance(self.quick_delivery_address_type, Unset):
            quick_delivery_address_type = UNSET
        else:
            quick_delivery_address_type = self.quick_delivery_address_type

        package_list: list[Any] | Unset = UNSET
        if not isinstance(self.package_list, Unset):
            package_list = self.package_list



        sr_tags: list[Any] | Unset = UNSET
        if not isinstance(self.sr_tags, Unset):
            sr_tags = self.sr_tags



        transliterated_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transliterated_fields, Unset):
            transliterated_fields = self.transliterated_fields.to_dict()

        international_order_tag: list[Any] | Unset = UNSET
        if not isinstance(self.international_order_tag, Unset):
            international_order_tag = self.international_order_tag



        on_hold_reason: list[Any] | Unset = UNSET
        if not isinstance(self.on_hold_reason, Unset):
            on_hold_reason = self.on_hold_reason



        on_hold_documents: list[Any] | Unset = UNSET
        if not isinstance(self.on_hold_documents, Unset):
            on_hold_documents = self.on_hold_documents



        on_hold_custom_query: list[Any] | Unset = UNSET
        if not isinstance(self.on_hold_custom_query, Unset):
            on_hold_custom_query = self.on_hold_custom_query



        courier_qc_image: list[Any] | Unset = UNSET
        if not isinstance(self.courier_qc_image, Unset):
            courier_qc_image = self.courier_qc_image



        shipping_bill = self.shipping_bill

        quick_pick: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quick_pick, Unset):
            quick_pick = self.quick_pick.to_dict()

        shipping_bill_number = self.shipping_bill_number

        comment = self.comment

        exc_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.exc_data, Unset):
            exc_data = self.exc_data.to_dict()

        awb_info_portals: list[Any] | Unset = UNSET
        if not isinstance(self.awb_info_portals, Unset):
            awb_info_portals = self.awb_info_portals



        omuni2_enabled = self.omuni2_enabled

        is_multi_drop = self.is_multi_drop

        drops: list[Any] | Unset = UNSET
        if not isinstance(self.drops, Unset):
            drops = self.drops



        awd_etds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.awd_etds, Unset):
            awd_etds = self.awd_etds.to_dict()

        is_via_indiapost_courier = self.is_via_indiapost_courier

        promise_courier_id: int | None | Unset
        if isinstance(self.promise_courier_id, Unset):
            promise_courier_id = UNSET
        else:
            promise_courier_id = self.promise_courier_id

        ebay_channel_id: int | None | Unset
        if isinstance(self.ebay_channel_id, Unset):
            ebay_channel_id = UNSET
        else:
            ebay_channel_id = self.ebay_channel_id

        is_passthrough = self.is_passthrough

        is_allopathic = self.is_allopathic

        international_meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.international_meta, Unset):
            international_meta = self.international_meta.to_dict()

        franchisee_seller: dict[str, Any] | Unset = UNSET
        if not isinstance(self.franchisee_seller, Unset):
            franchisee_seller = self.franchisee_seller.to_dict()

        rxp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rxp, Unset):
            rxp = self.rxp.to_dict()

        assigned_under_stress = self.assigned_under_stress

        currently_under_stressed = self.currently_under_stressed

        shipsure_intelligence_eligible = self.shipsure_intelligence_eligible

        symbo_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.symbo_details, Unset):
            symbo_details = self.symbo_details.to_dict()

        cluster_code = self.cluster_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name
        if base_channel_code is not UNSET:
            field_dict["base_channel_code"] = base_channel_code
        if is_international is not UNSET:
            field_dict["is_international"] = is_international
        if is_document is not UNSET:
            field_dict["is_document"] = is_document
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if customer_name is not UNSET:
            field_dict["customer_name"] = customer_name
        if customer_email is not UNSET:
            field_dict["customer_email"] = customer_email
        if customer_phone is not UNSET:
            field_dict["customer_phone"] = customer_phone
        if customer_address is not UNSET:
            field_dict["customer_address"] = customer_address
        if customer_address_2 is not UNSET:
            field_dict["customer_address_2"] = customer_address_2
        if customer_city is not UNSET:
            field_dict["customer_city"] = customer_city
        if customer_state is not UNSET:
            field_dict["customer_state"] = customer_state
        if customer_pincode is not UNSET:
            field_dict["customer_pincode"] = customer_pincode
        if customer_country is not UNSET:
            field_dict["customer_country"] = customer_country
        if pickup_code is not UNSET:
            field_dict["pickup_code"] = pickup_code
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if pickup_location_id is not UNSET:
            field_dict["pickup_location_id"] = pickup_location_id
        if pickup_id is not UNSET:
            field_dict["pickup_id"] = pickup_id
        if ship_type is not UNSET:
            field_dict["ship_type"] = ship_type
        if courier_mode is not UNSET:
            field_dict["courier_mode"] = courier_mode
        if currency is not UNSET:
            field_dict["currency"] = currency
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if exchange_rate_usd is not UNSET:
            field_dict["exchange_rate_usd"] = exchange_rate_usd
        if exchange_rate_inr is not UNSET:
            field_dict["exchange_rate_inr"] = exchange_rate_inr
        if state_code is not UNSET:
            field_dict["state_code"] = state_code
        if payment_status is not UNSET:
            field_dict["payment_status"] = payment_status
        if delivery_code is not UNSET:
            field_dict["delivery_code"] = delivery_code
        if total is not UNSET:
            field_dict["total"] = total
        if total_inr is not UNSET:
            field_dict["total_inr"] = total_inr
        if total_usd is not UNSET:
            field_dict["total_usd"] = total_usd
        if net_total is not UNSET:
            field_dict["net_total"] = net_total
        if other_charges is not UNSET:
            field_dict["other_charges"] = other_charges
        if other_discounts is not UNSET:
            field_dict["other_discounts"] = other_discounts
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if expedited is not UNSET:
            field_dict["expedited"] = expedited
        if sla is not UNSET:
            field_dict["sla"] = sla
        if cod is not UNSET:
            field_dict["cod"] = cod
        if tax is not UNSET:
            field_dict["tax"] = tax
        if total_kerala_cess is not UNSET:
            field_dict["total_kerala_cess"] = total_kerala_cess
        if discount is not UNSET:
            field_dict["discount"] = discount
        if status is not UNSET:
            field_dict["status"] = status
        if sub_status is not UNSET:
            field_dict["sub_status"] = sub_status
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if master_status is not UNSET:
            field_dict["master_status"] = master_status
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if purpose_of_shipment is not UNSET:
            field_dict["purpose_of_shipment"] = purpose_of_shipment
        if channel_created_at is not UNSET:
            field_dict["channel_created_at"] = channel_created_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if order_date is not UNSET:
            field_dict["order_date"] = order_date
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if products is not UNSET:
            field_dict["products"] = products
        if invoice_no is not UNSET:
            field_dict["invoice_no"] = invoice_no
        if shipments is not UNSET:
            field_dict["shipments"] = shipments
        if awb_data is not UNSET:
            field_dict["awb_data"] = awb_data
        if order_insurance is not UNSET:
            field_dict["order_insurance"] = order_insurance
        if return_pickup_data is not UNSET:
            field_dict["return_pickup_data"] = return_pickup_data
        if company_logo is not UNSET:
            field_dict["company_logo"] = company_logo
        if allow_return is not UNSET:
            field_dict["allow_return"] = allow_return
        if is_return is not UNSET:
            field_dict["is_return"] = is_return
        if is_incomplete is not UNSET:
            field_dict["is_incomplete"] = is_incomplete
        if errors is not UNSET:
            field_dict["errors"] = errors
        if payment_code is not UNSET:
            field_dict["payment_code"] = payment_code
        if coupon_is_visible is not UNSET:
            field_dict["coupon_is_visible"] = coupon_is_visible
        if coupons is not UNSET:
            field_dict["coupons"] = coupons
        if billing_city is not UNSET:
            field_dict["billing_city"] = billing_city
        if billing_name is not UNSET:
            field_dict["billing_name"] = billing_name
        if billing_email is not UNSET:
            field_dict["billing_email"] = billing_email
        if billing_phone is not UNSET:
            field_dict["billing_phone"] = billing_phone
        if billing_alternate_phone is not UNSET:
            field_dict["billing_alternate_phone"] = billing_alternate_phone
        if billing_state_name is not UNSET:
            field_dict["billing_state_name"] = billing_state_name
        if billing_address is not UNSET:
            field_dict["billing_address"] = billing_address
        if billing_country_name is not UNSET:
            field_dict["billing_country_name"] = billing_country_name
        if billing_pincode is not UNSET:
            field_dict["billing_pincode"] = billing_pincode
        if billing_address_2 is not UNSET:
            field_dict["billing_address_2"] = billing_address_2
        if billing_mobile_country_code is not UNSET:
            field_dict["billing_mobile_country_code"] = billing_mobile_country_code
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if billing_state_id is not UNSET:
            field_dict["billing_state_id"] = billing_state_id
        if billing_country_id is not UNSET:
            field_dict["billing_country_id"] = billing_country_id
        if freight_description is not UNSET:
            field_dict["freight_description"] = freight_description
        if reseller_name is not UNSET:
            field_dict["reseller_name"] = reseller_name
        if shipping_is_billing is not UNSET:
            field_dict["shipping_is_billing"] = shipping_is_billing
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if shipping_title is not UNSET:
            field_dict["shipping_title"] = shipping_title
        if allow_channel_order_sync is not UNSET:
            field_dict["allow_channel_order_sync"] = allow_channel_order_sync
        if uib_tooltip_text is not UNSET:
            field_dict["uib-tooltip-text"] = uib_tooltip_text
        if api_order_id is not UNSET:
            field_dict["api_order_id"] = api_order_id
        if allow_multiship is not UNSET:
            field_dict["allow_multiship"] = allow_multiship
        if other_sub_orders is not UNSET:
            field_dict["other_sub_orders"] = other_sub_orders
        if others is not UNSET:
            field_dict["others"] = others
        if is_order_verified is not UNSET:
            field_dict["is_order_verified"] = is_order_verified
        if extra_info is not UNSET:
            field_dict["extra_info"] = extra_info
        if dup is not UNSET:
            field_dict["dup"] = dup
        if is_blackbox_seller is not UNSET:
            field_dict["is_blackbox_seller"] = is_blackbox_seller
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if refund_detail is not UNSET:
            field_dict["refund_detail"] = refund_detail
        if pickup_address is not UNSET:
            field_dict["pickup_address"] = pickup_address
        if eway_bill_number is not UNSET:
            field_dict["eway_bill_number"] = eway_bill_number
        if eway_bill_url is not UNSET:
            field_dict["eway_bill_url"] = eway_bill_url
        if eway_required is not UNSET:
            field_dict["eway_required"] = eway_required
        if irn_no is not UNSET:
            field_dict["irn_no"] = irn_no
        if engage is not UNSET:
            field_dict["engage"] = engage
        if seller_can_edit is not UNSET:
            field_dict["seller_can_edit"] = seller_can_edit
        if seller_can_cancell is not UNSET:
            field_dict["seller_can_cancell"] = seller_can_cancell
        if is_post_ship_status is not UNSET:
            field_dict["is_post_ship_status"] = is_post_ship_status
        if order_tag is not UNSET:
            field_dict["order_tag"] = order_tag
        if qc_status is not UNSET:
            field_dict["qc_status"] = qc_status
        if qc_reason is not UNSET:
            field_dict["qc_reason"] = qc_reason
        if qc_image is not UNSET:
            field_dict["qc_image"] = qc_image
        if product_qc is not UNSET:
            field_dict["product_qc"] = product_qc
        if seller_request is not UNSET:
            field_dict["seller_request"] = seller_request
        if change_payment_mode is not UNSET:
            field_dict["change_payment_mode"] = change_payment_mode
        if etd_date is not UNSET:
            field_dict["etd_date"] = etd_date
        if out_for_delivery_date is not UNSET:
            field_dict["out_for_delivery_date"] = out_for_delivery_date
        if delivered_date is not UNSET:
            field_dict["delivered_date"] = delivered_date
        if remittance_date is not UNSET:
            field_dict["remittance_date"] = remittance_date
        if remittance_utr is not UNSET:
            field_dict["remittance_utr"] = remittance_utr
        if remittance_status is not UNSET:
            field_dict["remittance_status"] = remittance_status
        if insurance_excluded is not UNSET:
            field_dict["insurance_excluded"] = insurance_excluded
        if can_edit_dimension is not UNSET:
            field_dict["can_edit_dimension"] = can_edit_dimension
        if last_mile_awb is not UNSET:
            field_dict["last_mile_awb"] = last_mile_awb
        if show_last_mile_label_download is not UNSET:
            field_dict["show_last_mile_label_download"] = show_last_mile_label_download
        if last_mile_awb_track_url is not UNSET:
            field_dict["last_mile_awb_track_url"] = last_mile_awb_track_url
        if last_mile_courier_name is not UNSET:
            field_dict["last_mile_courier_name"] = last_mile_courier_name
        if rto_risk is not UNSET:
            field_dict["rto_risk"] = rto_risk
        if address_risk is not UNSET:
            field_dict["address_risk"] = address_risk
        if order_risk is not UNSET:
            field_dict["order_risk"] = order_risk
        if address_score is not UNSET:
            field_dict["address_score"] = address_score
        if address_category is not UNSET:
            field_dict["address_category"] = address_category
        if rto_show is not UNSET:
            field_dict["rto_show"] = rto_show
        if cod_charges is not UNSET:
            field_dict["cod_charges"] = cod_charges
        if cod_recieved_hover_text is not UNSET:
            field_dict["cod_recieved_hover_text"] = cod_recieved_hover_text
        if invoice_date is not UNSET:
            field_dict["invoice_date"] = invoice_date
        if document_status is not UNSET:
            field_dict["document_status"] = document_status
        if international_b2b is not UNSET:
            field_dict["international_b2b"] = international_b2b
        if international_order_type is not UNSET:
            field_dict["international_order_type"] = international_order_type
        if is_order_custom is not UNSET:
            field_dict["is_order_custom"] = is_order_custom
        if fba_order is not UNSET:
            field_dict["fba_order"] = fba_order
        if custom_clearance_mode is not UNSET:
            field_dict["custom_clearance_mode"] = custom_clearance_mode
        if cpsc_compliance is not UNSET:
            field_dict["cpsc_compliance"] = cpsc_compliance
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
        if package_list is not UNSET:
            field_dict["package_list"] = package_list
        if sr_tags is not UNSET:
            field_dict["sr_tags"] = sr_tags
        if transliterated_fields is not UNSET:
            field_dict["transliterated_fields"] = transliterated_fields
        if international_order_tag is not UNSET:
            field_dict["international_order_tag"] = international_order_tag
        if on_hold_reason is not UNSET:
            field_dict["on_hold_reason"] = on_hold_reason
        if on_hold_documents is not UNSET:
            field_dict["on_hold_documents"] = on_hold_documents
        if on_hold_custom_query is not UNSET:
            field_dict["on_hold_custom_query"] = on_hold_custom_query
        if courier_qc_image is not UNSET:
            field_dict["courier_qc_image"] = courier_qc_image
        if shipping_bill is not UNSET:
            field_dict["shipping_bill"] = shipping_bill
        if quick_pick is not UNSET:
            field_dict["quick_pick"] = quick_pick
        if shipping_bill_number is not UNSET:
            field_dict["shipping_bill_number"] = shipping_bill_number
        if comment is not UNSET:
            field_dict["comment"] = comment
        if exc_data is not UNSET:
            field_dict["exc_data"] = exc_data
        if awb_info_portals is not UNSET:
            field_dict["awb_info_portals"] = awb_info_portals
        if omuni2_enabled is not UNSET:
            field_dict["omuni2_enabled"] = omuni2_enabled
        if is_multi_drop is not UNSET:
            field_dict["is_multi_drop"] = is_multi_drop
        if drops is not UNSET:
            field_dict["drops"] = drops
        if awd_etds is not UNSET:
            field_dict["awd_etds"] = awd_etds
        if is_via_indiapost_courier is not UNSET:
            field_dict["is_via_indiapost_courier"] = is_via_indiapost_courier
        if promise_courier_id is not UNSET:
            field_dict["promise_courier_id"] = promise_courier_id
        if ebay_channel_id is not UNSET:
            field_dict["ebay_channel_id"] = ebay_channel_id
        if is_passthrough is not UNSET:
            field_dict["is_passthrough"] = is_passthrough
        if is_allopathic is not UNSET:
            field_dict["is_allopathic"] = is_allopathic
        if international_meta is not UNSET:
            field_dict["international_meta"] = international_meta
        if franchisee_seller is not UNSET:
            field_dict["franchisee_seller"] = franchisee_seller
        if rxp is not UNSET:
            field_dict["rxp"] = rxp
        if assigned_under_stress is not UNSET:
            field_dict["assigned_under_stress"] = assigned_under_stress
        if currently_under_stressed is not UNSET:
            field_dict["currently_under_stressed"] = currently_under_stressed
        if shipsure_intelligence_eligible is not UNSET:
            field_dict["shipsure_intelligence_eligible"] = shipsure_intelligence_eligible
        if symbo_details is not UNSET:
            field_dict["symbo_details"] = symbo_details
        if cluster_code is not UNSET:
            field_dict["cluster_code"] = cluster_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_awb_data import OrderAwbData # noqa: PLC0415
        from ..models.order_awd_etds import OrderAwdEtds # noqa: PLC0415
        from ..models.order_cpsc_compliance_type_0 import OrderCpscComplianceType0 # noqa: PLC0415
        from ..models.order_engage_type_0 import OrderEngageType0 # noqa: PLC0415
        from ..models.order_exc_data import OrderExcData # noqa: PLC0415
        from ..models.order_extra_info import OrderExtraInfo # noqa: PLC0415
        from ..models.order_franchisee_seller import OrderFranchiseeSeller # noqa: PLC0415
        from ..models.order_international_meta import OrderInternationalMeta # noqa: PLC0415
        from ..models.order_line import OrderLine # noqa: PLC0415
        from ..models.order_order_insurance import OrderOrderInsurance # noqa: PLC0415
        from ..models.order_others import OrderOthers # noqa: PLC0415
        from ..models.order_pickup_address_type_0 import OrderPickupAddressType0 # noqa: PLC0415
        from ..models.order_product_qc_item import OrderProductQcItem # noqa: PLC0415
        from ..models.order_quick_pick import OrderQuickPick # noqa: PLC0415
        from ..models.order_refund_detail import OrderRefundDetail # noqa: PLC0415
        from ..models.order_return_pickup_data import OrderReturnPickupData # noqa: PLC0415
        from ..models.order_rxp import OrderRxp # noqa: PLC0415
        from ..models.order_seller_request_type_0 import OrderSellerRequestType0 # noqa: PLC0415
        from ..models.order_shipment import OrderShipment # noqa: PLC0415
        from ..models.order_symbo_details import OrderSymboDetails # noqa: PLC0415
        from ..models.order_transliterated_fields import OrderTransliteratedFields # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        channel_name = d.pop("channel_name", UNSET)

        base_channel_code = d.pop("base_channel_code", UNSET)

        is_international = d.pop("is_international", UNSET)

        is_document = d.pop("is_document", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        customer_name = d.pop("customer_name", UNSET)

        customer_email = d.pop("customer_email", UNSET)

        customer_phone = d.pop("customer_phone", UNSET)

        customer_address = d.pop("customer_address", UNSET)

        def _parse_customer_address_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_address_2 = _parse_customer_address_2(d.pop("customer_address_2", UNSET))


        customer_city = d.pop("customer_city", UNSET)

        customer_state = d.pop("customer_state", UNSET)

        customer_pincode = d.pop("customer_pincode", UNSET)

        customer_country = d.pop("customer_country", UNSET)

        pickup_code = d.pop("pickup_code", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        pickup_location_id = d.pop("pickup_location_id", UNSET)

        pickup_id = d.pop("pickup_id", UNSET)

        ship_type = d.pop("ship_type", UNSET)

        courier_mode = d.pop("courier_mode", UNSET)

        currency = d.pop("currency", UNSET)

        country_code = d.pop("country_code", UNSET)

        exchange_rate_usd = d.pop("exchange_rate_usd", UNSET)

        exchange_rate_inr = d.pop("exchange_rate_inr", UNSET)

        state_code = d.pop("state_code", UNSET)

        payment_status = d.pop("payment_status", UNSET)

        delivery_code = d.pop("delivery_code", UNSET)

        total = d.pop("total", UNSET)

        total_inr = d.pop("total_inr", UNSET)

        total_usd = d.pop("total_usd", UNSET)

        net_total = d.pop("net_total", UNSET)

        other_charges = d.pop("other_charges", UNSET)

        other_discounts = d.pop("other_discounts", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        expedited = d.pop("expedited", UNSET)

        sla = d.pop("sla", UNSET)

        cod = d.pop("cod", UNSET)

        tax = d.pop("tax", UNSET)

        total_kerala_cess = d.pop("total_kerala_cess", UNSET)

        discount = d.pop("discount", UNSET)

        status = d.pop("status", UNSET)

        def _parse_sub_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub_status = _parse_sub_status(d.pop("sub_status", UNSET))


        status_code = d.pop("status_code", UNSET)

        master_status = d.pop("master_status", UNSET)

        payment_method = d.pop("payment_method", UNSET)

        purpose_of_shipment = d.pop("purpose_of_shipment", UNSET)

        channel_created_at = d.pop("channel_created_at", UNSET)

        created_at = d.pop("created_at", UNSET)

        order_date = d.pop("order_date", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        _products = d.pop("products", UNSET)
        products: list[OrderLine] | Unset = UNSET
        if _products is not UNSET:
            products = []
            for products_item_data in _products:
                products_item = OrderLine.from_dict(products_item_data)



                products.append(products_item)


        invoice_no = d.pop("invoice_no", UNSET)

        _shipments = d.pop("shipments", UNSET)
        shipments: OrderShipment | Unset
        if isinstance(_shipments,  Unset):
            shipments = UNSET
        else:
            shipments = OrderShipment.from_dict(_shipments)




        _awb_data = d.pop("awb_data", UNSET)
        awb_data: OrderAwbData | Unset
        if isinstance(_awb_data,  Unset):
            awb_data = UNSET
        else:
            awb_data = OrderAwbData.from_dict(_awb_data)




        _order_insurance = d.pop("order_insurance", UNSET)
        order_insurance: OrderOrderInsurance | Unset
        if isinstance(_order_insurance,  Unset):
            order_insurance = UNSET
        else:
            order_insurance = OrderOrderInsurance.from_dict(_order_insurance)




        _return_pickup_data = d.pop("return_pickup_data", UNSET)
        return_pickup_data: OrderReturnPickupData | Unset
        if isinstance(_return_pickup_data,  Unset):
            return_pickup_data = UNSET
        else:
            return_pickup_data = OrderReturnPickupData.from_dict(_return_pickup_data)




        def _parse_company_logo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_logo = _parse_company_logo(d.pop("company_logo", UNSET))


        allow_return = d.pop("allow_return", UNSET)

        is_return = d.pop("is_return", UNSET)

        is_incomplete = d.pop("is_incomplete", UNSET)

        def _parse_errors(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                errors_type_0 = cast(list[Any], data)

                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None | Unset, data)

        errors = _parse_errors(d.pop("errors", UNSET))


        def _parse_payment_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_code = _parse_payment_code(d.pop("payment_code", UNSET))


        coupon_is_visible = d.pop("coupon_is_visible", UNSET)

        coupons = cast(list[Any], d.pop("coupons", UNSET))


        billing_city = d.pop("billing_city", UNSET)

        billing_name = d.pop("billing_name", UNSET)

        billing_email = d.pop("billing_email", UNSET)

        billing_phone = d.pop("billing_phone", UNSET)

        billing_alternate_phone = d.pop("billing_alternate_phone", UNSET)

        billing_state_name = d.pop("billing_state_name", UNSET)

        billing_address = d.pop("billing_address", UNSET)

        billing_country_name = d.pop("billing_country_name", UNSET)

        billing_pincode = d.pop("billing_pincode", UNSET)

        billing_address_2 = d.pop("billing_address_2", UNSET)

        billing_mobile_country_code = d.pop("billing_mobile_country_code", UNSET)

        isd_code = d.pop("isd_code", UNSET)

        billing_state_id = d.pop("billing_state_id", UNSET)

        billing_country_id = d.pop("billing_country_id", UNSET)

        freight_description = d.pop("freight_description", UNSET)

        reseller_name = d.pop("reseller_name", UNSET)

        shipping_is_billing = d.pop("shipping_is_billing", UNSET)

        company_name = d.pop("company_name", UNSET)

        shipping_title = d.pop("shipping_title", UNSET)

        allow_channel_order_sync = d.pop("allow_channel_order_sync", UNSET)

        uib_tooltip_text = d.pop("uib-tooltip-text", UNSET)

        api_order_id = d.pop("api_order_id", UNSET)

        allow_multiship = d.pop("allow_multiship", UNSET)

        other_sub_orders = cast(list[Any], d.pop("other_sub_orders", UNSET))


        _others = d.pop("others", UNSET)
        others: OrderOthers | Unset
        if isinstance(_others,  Unset):
            others = UNSET
        else:
            others = OrderOthers.from_dict(_others)




        is_order_verified = d.pop("is_order_verified", UNSET)

        _extra_info = d.pop("extra_info", UNSET)
        extra_info: OrderExtraInfo | Unset
        if isinstance(_extra_info,  Unset):
            extra_info = UNSET
        else:
            extra_info = OrderExtraInfo.from_dict(_extra_info)




        dup = d.pop("dup", UNSET)

        is_blackbox_seller = d.pop("is_blackbox_seller", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        _refund_detail = d.pop("refund_detail", UNSET)
        refund_detail: OrderRefundDetail | Unset
        if isinstance(_refund_detail,  Unset):
            refund_detail = UNSET
        else:
            refund_detail = OrderRefundDetail.from_dict(_refund_detail)




        def _parse_pickup_address(data: object) -> list[Any] | OrderPickupAddressType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pickup_address_type_0 = OrderPickupAddressType0.from_dict(data)



                return pickup_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            pickup_address_type_1 = cast(list[Any], data)

            return pickup_address_type_1

        pickup_address = _parse_pickup_address(d.pop("pickup_address", UNSET))


        eway_bill_number = d.pop("eway_bill_number", UNSET)

        eway_bill_url = d.pop("eway_bill_url", UNSET)

        eway_required = d.pop("eway_required", UNSET)

        irn_no = d.pop("irn_no", UNSET)

        def _parse_engage(data: object) -> None | OrderEngageType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                engage_type_0 = OrderEngageType0.from_dict(data)



                return engage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrderEngageType0 | Unset, data)

        engage = _parse_engage(d.pop("engage", UNSET))


        seller_can_edit = d.pop("seller_can_edit", UNSET)

        seller_can_cancell = d.pop("seller_can_cancell", UNSET)

        is_post_ship_status = d.pop("is_post_ship_status", UNSET)

        order_tag = cast(list[str], d.pop("order_tag", UNSET))


        qc_status = d.pop("qc_status", UNSET)

        def _parse_qc_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        qc_reason = _parse_qc_reason(d.pop("qc_reason", UNSET))


        qc_image = cast(list[Any], d.pop("qc_image", UNSET))


        _product_qc = d.pop("product_qc", UNSET)
        product_qc: list[OrderProductQcItem] | Unset = UNSET
        if _product_qc is not UNSET:
            product_qc = []
            for product_qc_item_data in _product_qc:
                product_qc_item = OrderProductQcItem.from_dict(product_qc_item_data)



                product_qc.append(product_qc_item)


        def _parse_seller_request(data: object) -> None | OrderSellerRequestType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seller_request_type_0 = OrderSellerRequestType0.from_dict(data)



                return seller_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrderSellerRequestType0 | Unset, data)

        seller_request = _parse_seller_request(d.pop("seller_request", UNSET))


        change_payment_mode = d.pop("change_payment_mode", UNSET)

        def _parse_etd_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        etd_date = _parse_etd_date(d.pop("etd_date", UNSET))


        def _parse_out_for_delivery_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        out_for_delivery_date = _parse_out_for_delivery_date(d.pop("out_for_delivery_date", UNSET))


        def _parse_delivered_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivered_date = _parse_delivered_date(d.pop("delivered_date", UNSET))


        def _parse_remittance_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        remittance_date = _parse_remittance_date(d.pop("remittance_date", UNSET))


        def _parse_remittance_utr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        remittance_utr = _parse_remittance_utr(d.pop("remittance_utr", UNSET))


        def _parse_remittance_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        remittance_status = _parse_remittance_status(d.pop("remittance_status", UNSET))


        insurance_excluded = d.pop("insurance_excluded", UNSET)

        can_edit_dimension = d.pop("can_edit_dimension", UNSET)

        def _parse_last_mile_awb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_mile_awb = _parse_last_mile_awb(d.pop("last_mile_awb", UNSET))


        show_last_mile_label_download = d.pop("show_last_mile_label_download", UNSET)

        def _parse_last_mile_awb_track_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_mile_awb_track_url = _parse_last_mile_awb_track_url(d.pop("last_mile_awb_track_url", UNSET))


        def _parse_last_mile_courier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_mile_courier_name = _parse_last_mile_courier_name(d.pop("last_mile_courier_name", UNSET))


        rto_risk = d.pop("rto_risk", UNSET)

        address_risk = d.pop("address_risk", UNSET)

        order_risk = d.pop("order_risk", UNSET)

        address_score = d.pop("address_score", UNSET)

        address_category = d.pop("address_category", UNSET)

        rto_show = d.pop("rto_show", UNSET)

        cod_charges = d.pop("cod_charges", UNSET)

        cod_recieved_hover_text = d.pop("cod_recieved_hover_text", UNSET)

        invoice_date = d.pop("invoice_date", UNSET)

        document_status = d.pop("document_status", UNSET)

        international_b2b = d.pop("international_b2b", UNSET)

        international_order_type = d.pop("international_order_type", UNSET)

        is_order_custom = d.pop("is_order_custom", UNSET)

        fba_order = d.pop("fba_order", UNSET)

        custom_clearance_mode = d.pop("custom_clearance_mode", UNSET)

        def _parse_cpsc_compliance(data: object) -> None | OrderCpscComplianceType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cpsc_compliance_type_0 = OrderCpscComplianceType0.from_dict(data)



                return cpsc_compliance_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrderCpscComplianceType0 | Unset, data)

        cpsc_compliance = _parse_cpsc_compliance(d.pop("cpsc_compliance", UNSET))


        def _parse_quick_pickup_address_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        quick_pickup_address_id = _parse_quick_pickup_address_id(d.pop("quick_pickup_address_id", UNSET))


        def _parse_quick_delivery_address_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                quick_delivery_address_ids_type_0 = cast(list[str], data)

                return quick_delivery_address_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        quick_delivery_address_ids = _parse_quick_delivery_address_ids(d.pop("quick_delivery_address_ids", UNSET))


        def _parse_quick_delivery_pickup_address_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        quick_delivery_pickup_address_id = _parse_quick_delivery_pickup_address_id(d.pop("quick_delivery_pickup_address_id", UNSET))


        def _parse_quick_pickup_address_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quick_pickup_address_type = _parse_quick_pickup_address_type(d.pop("quick_pickup_address_type", UNSET))


        def _parse_quick_delivery_address_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quick_delivery_address_type = _parse_quick_delivery_address_type(d.pop("quick_delivery_address_type", UNSET))


        package_list = cast(list[Any], d.pop("package_list", UNSET))


        sr_tags = cast(list[Any], d.pop("sr_tags", UNSET))


        _transliterated_fields = d.pop("transliterated_fields", UNSET)
        transliterated_fields: OrderTransliteratedFields | Unset
        if isinstance(_transliterated_fields,  Unset):
            transliterated_fields = UNSET
        else:
            transliterated_fields = OrderTransliteratedFields.from_dict(_transliterated_fields)




        international_order_tag = cast(list[Any], d.pop("international_order_tag", UNSET))


        on_hold_reason = cast(list[Any], d.pop("on_hold_reason", UNSET))


        on_hold_documents = cast(list[Any], d.pop("on_hold_documents", UNSET))


        on_hold_custom_query = cast(list[Any], d.pop("on_hold_custom_query", UNSET))


        courier_qc_image = cast(list[Any], d.pop("courier_qc_image", UNSET))


        shipping_bill = d.pop("shipping_bill", UNSET)

        _quick_pick = d.pop("quick_pick", UNSET)
        quick_pick: OrderQuickPick | Unset
        if isinstance(_quick_pick,  Unset):
            quick_pick = UNSET
        else:
            quick_pick = OrderQuickPick.from_dict(_quick_pick)




        shipping_bill_number = d.pop("shipping_bill_number", UNSET)

        comment = d.pop("comment", UNSET)

        _exc_data = d.pop("exc_data", UNSET)
        exc_data: OrderExcData | Unset
        if isinstance(_exc_data,  Unset):
            exc_data = UNSET
        else:
            exc_data = OrderExcData.from_dict(_exc_data)




        awb_info_portals = cast(list[Any], d.pop("awb_info_portals", UNSET))


        omuni2_enabled = d.pop("omuni2_enabled", UNSET)

        is_multi_drop = d.pop("is_multi_drop", UNSET)

        drops = cast(list[Any], d.pop("drops", UNSET))


        _awd_etds = d.pop("awd_etds", UNSET)
        awd_etds: OrderAwdEtds | Unset
        if isinstance(_awd_etds,  Unset):
            awd_etds = UNSET
        else:
            awd_etds = OrderAwdEtds.from_dict(_awd_etds)




        is_via_indiapost_courier = d.pop("is_via_indiapost_courier", UNSET)

        def _parse_promise_courier_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        promise_courier_id = _parse_promise_courier_id(d.pop("promise_courier_id", UNSET))


        def _parse_ebay_channel_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ebay_channel_id = _parse_ebay_channel_id(d.pop("ebay_channel_id", UNSET))


        is_passthrough = d.pop("is_passthrough", UNSET)

        is_allopathic = d.pop("is_allopathic", UNSET)

        _international_meta = d.pop("international_meta", UNSET)
        international_meta: OrderInternationalMeta | Unset
        if isinstance(_international_meta,  Unset):
            international_meta = UNSET
        else:
            international_meta = OrderInternationalMeta.from_dict(_international_meta)




        _franchisee_seller = d.pop("franchisee_seller", UNSET)
        franchisee_seller: OrderFranchiseeSeller | Unset
        if isinstance(_franchisee_seller,  Unset):
            franchisee_seller = UNSET
        else:
            franchisee_seller = OrderFranchiseeSeller.from_dict(_franchisee_seller)




        _rxp = d.pop("rxp", UNSET)
        rxp: OrderRxp | Unset
        if isinstance(_rxp,  Unset):
            rxp = UNSET
        else:
            rxp = OrderRxp.from_dict(_rxp)




        assigned_under_stress = d.pop("assigned_under_stress", UNSET)

        currently_under_stressed = d.pop("currently_under_stressed", UNSET)

        shipsure_intelligence_eligible = d.pop("shipsure_intelligence_eligible", UNSET)

        _symbo_details = d.pop("symbo_details", UNSET)
        symbo_details: OrderSymboDetails | Unset
        if isinstance(_symbo_details,  Unset):
            symbo_details = UNSET
        else:
            symbo_details = OrderSymboDetails.from_dict(_symbo_details)




        cluster_code = d.pop("cluster_code", UNSET)

        order = cls(
            id=id,
            channel_id=channel_id,
            channel_name=channel_name,
            base_channel_code=base_channel_code,
            is_international=is_international,
            is_document=is_document,
            channel_order_id=channel_order_id,
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            customer_address=customer_address,
            customer_address_2=customer_address_2,
            customer_city=customer_city,
            customer_state=customer_state,
            customer_pincode=customer_pincode,
            customer_country=customer_country,
            pickup_code=pickup_code,
            pickup_location=pickup_location,
            pickup_location_id=pickup_location_id,
            pickup_id=pickup_id,
            ship_type=ship_type,
            courier_mode=courier_mode,
            currency=currency,
            country_code=country_code,
            exchange_rate_usd=exchange_rate_usd,
            exchange_rate_inr=exchange_rate_inr,
            state_code=state_code,
            payment_status=payment_status,
            delivery_code=delivery_code,
            total=total,
            total_inr=total_inr,
            total_usd=total_usd,
            net_total=net_total,
            other_charges=other_charges,
            other_discounts=other_discounts,
            giftwrap_charges=giftwrap_charges,
            expedited=expedited,
            sla=sla,
            cod=cod,
            tax=tax,
            total_kerala_cess=total_kerala_cess,
            discount=discount,
            status=status,
            sub_status=sub_status,
            status_code=status_code,
            master_status=master_status,
            payment_method=payment_method,
            purpose_of_shipment=purpose_of_shipment,
            channel_created_at=channel_created_at,
            created_at=created_at,
            order_date=order_date,
            updated_at=updated_at,
            products=products,
            invoice_no=invoice_no,
            shipments=shipments,
            awb_data=awb_data,
            order_insurance=order_insurance,
            return_pickup_data=return_pickup_data,
            company_logo=company_logo,
            allow_return=allow_return,
            is_return=is_return,
            is_incomplete=is_incomplete,
            errors=errors,
            payment_code=payment_code,
            coupon_is_visible=coupon_is_visible,
            coupons=coupons,
            billing_city=billing_city,
            billing_name=billing_name,
            billing_email=billing_email,
            billing_phone=billing_phone,
            billing_alternate_phone=billing_alternate_phone,
            billing_state_name=billing_state_name,
            billing_address=billing_address,
            billing_country_name=billing_country_name,
            billing_pincode=billing_pincode,
            billing_address_2=billing_address_2,
            billing_mobile_country_code=billing_mobile_country_code,
            isd_code=isd_code,
            billing_state_id=billing_state_id,
            billing_country_id=billing_country_id,
            freight_description=freight_description,
            reseller_name=reseller_name,
            shipping_is_billing=shipping_is_billing,
            company_name=company_name,
            shipping_title=shipping_title,
            allow_channel_order_sync=allow_channel_order_sync,
            uib_tooltip_text=uib_tooltip_text,
            api_order_id=api_order_id,
            allow_multiship=allow_multiship,
            other_sub_orders=other_sub_orders,
            others=others,
            is_order_verified=is_order_verified,
            extra_info=extra_info,
            dup=dup,
            is_blackbox_seller=is_blackbox_seller,
            shipping_method=shipping_method,
            refund_detail=refund_detail,
            pickup_address=pickup_address,
            eway_bill_number=eway_bill_number,
            eway_bill_url=eway_bill_url,
            eway_required=eway_required,
            irn_no=irn_no,
            engage=engage,
            seller_can_edit=seller_can_edit,
            seller_can_cancell=seller_can_cancell,
            is_post_ship_status=is_post_ship_status,
            order_tag=order_tag,
            qc_status=qc_status,
            qc_reason=qc_reason,
            qc_image=qc_image,
            product_qc=product_qc,
            seller_request=seller_request,
            change_payment_mode=change_payment_mode,
            etd_date=etd_date,
            out_for_delivery_date=out_for_delivery_date,
            delivered_date=delivered_date,
            remittance_date=remittance_date,
            remittance_utr=remittance_utr,
            remittance_status=remittance_status,
            insurance_excluded=insurance_excluded,
            can_edit_dimension=can_edit_dimension,
            last_mile_awb=last_mile_awb,
            show_last_mile_label_download=show_last_mile_label_download,
            last_mile_awb_track_url=last_mile_awb_track_url,
            last_mile_courier_name=last_mile_courier_name,
            rto_risk=rto_risk,
            address_risk=address_risk,
            order_risk=order_risk,
            address_score=address_score,
            address_category=address_category,
            rto_show=rto_show,
            cod_charges=cod_charges,
            cod_recieved_hover_text=cod_recieved_hover_text,
            invoice_date=invoice_date,
            document_status=document_status,
            international_b2b=international_b2b,
            international_order_type=international_order_type,
            is_order_custom=is_order_custom,
            fba_order=fba_order,
            custom_clearance_mode=custom_clearance_mode,
            cpsc_compliance=cpsc_compliance,
            quick_pickup_address_id=quick_pickup_address_id,
            quick_delivery_address_ids=quick_delivery_address_ids,
            quick_delivery_pickup_address_id=quick_delivery_pickup_address_id,
            quick_pickup_address_type=quick_pickup_address_type,
            quick_delivery_address_type=quick_delivery_address_type,
            package_list=package_list,
            sr_tags=sr_tags,
            transliterated_fields=transliterated_fields,
            international_order_tag=international_order_tag,
            on_hold_reason=on_hold_reason,
            on_hold_documents=on_hold_documents,
            on_hold_custom_query=on_hold_custom_query,
            courier_qc_image=courier_qc_image,
            shipping_bill=shipping_bill,
            quick_pick=quick_pick,
            shipping_bill_number=shipping_bill_number,
            comment=comment,
            exc_data=exc_data,
            awb_info_portals=awb_info_portals,
            omuni2_enabled=omuni2_enabled,
            is_multi_drop=is_multi_drop,
            drops=drops,
            awd_etds=awd_etds,
            is_via_indiapost_courier=is_via_indiapost_courier,
            promise_courier_id=promise_courier_id,
            ebay_channel_id=ebay_channel_id,
            is_passthrough=is_passthrough,
            is_allopathic=is_allopathic,
            international_meta=international_meta,
            franchisee_seller=franchisee_seller,
            rxp=rxp,
            assigned_under_stress=assigned_under_stress,
            currently_under_stressed=currently_under_stressed,
            shipsure_intelligence_eligible=shipsure_intelligence_eligible,
            symbo_details=symbo_details,
            cluster_code=cluster_code,
        )


        order.additional_properties = d
        return order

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
