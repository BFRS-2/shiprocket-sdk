from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_orders_response_200_data_item_activities_item_type_0 import ListOrdersResponse200DataItemActivitiesItemType0
  from ..models.list_orders_response_200_data_item_awb_data import ListOrdersResponse200DataItemAwbData
  from ..models.list_orders_response_200_data_item_others import ListOrdersResponse200DataItemOthers
  from ..models.list_orders_response_200_data_item_package_list import ListOrdersResponse200DataItemPackageList
  from ..models.list_orders_response_200_data_item_pickup_address_detail import ListOrdersResponse200DataItemPickupAddressDetail
  from ..models.list_orders_response_200_data_item_products_item import ListOrdersResponse200DataItemProductsItem
  from ..models.list_orders_response_200_data_item_return_pickup_data import ListOrdersResponse200DataItemReturnPickupData
  from ..models.list_orders_response_200_data_item_rto_address import ListOrdersResponse200DataItemRtoAddress
  from ..models.list_orders_response_200_data_item_rxp import ListOrdersResponse200DataItemRxp
  from ..models.list_orders_response_200_data_item_shipments_item import ListOrdersResponse200DataItemShipmentsItem





T = TypeVar("T", bound="ListOrdersResponse200DataItem")



@_attrs_define
class ListOrdersResponse200DataItem:
    """ 
        Attributes:
            id (int | Unset): Internal order id.
            channel_id (int | Unset): Sales channel id.
            base_channel_code (str | Unset): Base channel code (e.g. shopify, woocommerce).
            customer_alternate_phone (str | Unset): Alternate phone captured at checkout.
            payment_status (str | Unset): Payment status of the order.
            total (float | Unset): Order grand total.
            tax (float | Unset): Order tax amount.
            shipping_method (str | Unset): Shipping method code.
            ship_type (str | Unset): Shipment type (forward/reverse/etc.).
            mode_of_transport (str | Unset): Mode of transport for the shipment.
            rto_risk (str | Unset): RTO risk band attached to the order.
            expedited (int | Unset): Expedited shipping flag.
            status_code (int | Unset): Resolved order status string.
            cod_recieved_hover_text (str | Unset): 'Payment received successfully on <date>' once the COD amount has been
                paid out; empty otherwise.
            is_international (int | Unset): International order flag.
            purpose_of_shipment (str | Unset): Purpose-of-shipment classification.
            products (list[ListOrdersResponse200DataItemProductsItem] | Unset): Transformed order products.
            activities (list[ListOrdersResponse200DataItemActivitiesItemType0 | str] | Unset): Activity timeline for the
                order (when allow_activity=1).
            allow_return (int | Unset): Whether return is allowed for the order.
            is_incomplete (int | Unset): Flags orders missing required fields.
            pickup_exception_reason (str | Unset): Latest pickup exception reason if any.
            is_via_indiapost_courier (bool | Unset): Whether the order was assigned to India Post.
            escalation_status (str | Unset): Tracking escalation status.
            escalation_id (int | Unset): Tracking escalation id.
            others (ListOrdersResponse200DataItemOthers | Unset): Misc. flags and indicators for the order.
            package_list (ListOrdersResponse200DataItemPackageList | Unset): Package list built from the order's products
                and stored package details.
            pickup_address_detail (ListOrdersResponse200DataItemPickupAddressDetail | Unset): Pickup address details for the
                order.
            rto_address (ListOrdersResponse200DataItemRtoAddress | Unset): RTO address details for the order.
            re_escalate (int | Unset): Re-escalation flag.
            seller_request (str | Unset): Latest seller-request data attached to the shipment.
            is_return (int | Unset): Return order indicator.
            has_calls (bool | Unset): Whether call activity exists for the order.
            delay_reason (str | Unset): Delivery delay reason.
            etd_date (str | Unset): Estimated date of delivery.
            out_for_delivery_date (str | Unset): Out-for-delivery timestamp.
            product_quantity (int | Unset): Total product quantity in the order.
            rto_prediction (str | Unset): RTO prediction value.
            rto_show (int | Unset): Whether RTO information is shown.
            rto_reason (str | Unset): RTO reason text.
            rto_escalate (int | Unset): RTO-escalation flag.
            rto_re_escalate (int | Unset): RTO re-escalation flag.
            rto_escalate_history (list[Any] | Unset): Historical RTO-escalation count.
            rto_escalate_status (str | Unset): RTO-escalation status.
            rto_edd (str | Unset): RTO EDD.
            zone (str | Unset): Delivery zone.
            delivery_country (str | Unset): Customer/destination country.
            other_charges (float | Unset): Other charges on the order.
            giftwrap_charges (float | Unset): Gift-wrap charges.
            awb_info_portals (list[Any] | Unset): AWB info portal links.
            claim_id (int | Unset): Id of the latest claim on the order; null when there is none or it was rejected.
            show_claim_history (int | Unset): Whether to show claim history.
            invoice_no (str | Unset): Invoice number for the first shipment.
            rxp (ListOrdersResponse200DataItemRxp | Unset): Reverse-pickup metadata.
            edd_remark (str | Unset): EDD remark.
            is_delayed (str | Unset): Delay flag.
            is_early (str | Unset): Early-delivery flag.
            updated_edd_date (str | Unset): Updated EDD date.
            allow_edd_history (int | Unset): Whether EDD history is allowed.
            last_mile_awb_track_url (str | Unset):
            last_mile_courier_name (str | Unset):
            channel_name (str | Unset):
            channel_order_id (str | Unset):
            customer_name (str | Unset):
            customer_email (str | Unset):
            customer_phone (str | Unset): Buyer phone number. Masked as xxxxxxxxxx when phone masking applies to your
                account.
            customer_address (str | Unset):
            customer_address_2 (str | Unset):
            customer_city (str | Unset):
            customer_state (str | Unset):
            customer_pincode (str | Unset):
            customer_country (str | Unset):
            customer_latitude (str | Unset):
            customer_longitude (str | Unset):
            pickup_location (str | Unset):
            package_instructions (str | Unset):
            order_type (str | Unset):
            is_smart_order (int | Unset):
            sla (str | Unset):
            return_pickup_data (ListOrdersResponse200DataItemReturnPickupData | Unset):
            status (str | Unset):
            eway_bill_number (str | Unset):
            eway_required (int | Unset):
            awd_etds (str | Unset):
            master_status (str | Unset):
            payment_method (str | Unset):
            change_payment_mode (int | Unset):
            document_status (str | Unset):
            international_b2b (int | Unset):
            is_order_custom (int | Unset):
            channel_created_at (str | Unset):
            created_at (str | Unset):
            updated_at (str | Unset):
            updated_on (str | Unset):
            pickup_boy_name (str | Unset):
            pickup_boy_contact_no (str | Unset):
            shipments (list[ListOrdersResponse200DataItemShipmentsItem] | Unset):
            cod (int | Unset): 1 when payment_method is COD, else 0.
            errors (list[Any] | Unset):
            show_escalation_btn (int | Unset):
            show_escalation_btn_international (int | Unset):
            pii_removed (int | Unset):
            allow_multiship (int | Unset):
            order_tag (str | Unset):
            sr_tags (list[Any] | Unset):
            international_order_tag (str | Unset):
            delay_reason_code (str | Unset):
            delivered_date (str | Unset):
            quick_pick (int | Unset):
            on_hold_reason (str | Unset):
            on_hold_custom_query (str | Unset):
            comment (str | Unset):
            omuni2_enabled (int | Unset):
            promise_courier_id (int | Unset):
            is_passthrough (int | Unset):
            is_allopathic (int | Unset):
            quick_eligible (int | Unset):
            assigned_under_stress (int | Unset):
            currently_under_stressed (int | Unset):
            awb_data (ListOrdersResponse200DataItemAwbData | Unset): AWB and courier details for the order's shipments.
            first_out_for_delivery_date (str | Unset): When the shipment first went out for delivery.
            picked_up_date (str | Unset): When the shipment was picked up.
            brand_name (str | Unset): Channel brand name.
            escalation_history (list[Any] | Unset):
            last_mile_awb (Any | Unset):
            show_last_mile_label_download (Any | Unset):
            international_order_type (Any | Unset):
            engage (Any | Unset):
            total_dead_weight (Any | Unset):
            total_volumetric_weight (Any | Unset):
            total_order_value (Any | Unset):
            boxes (Any | Unset):
            is_insurance_opt (Any | Unset):
            pickup_booked_date (Any | Unset):
            delivery_delayed (Any | Unset):
            discount (Any | Unset):
            is_repeat_customer (Any | Unset):
            customer_phone_unmasked (Any | Unset):
            cluster_code (Any | Unset):
     """

    id: int | Unset = UNSET
    channel_id: int | Unset = UNSET
    base_channel_code: str | Unset = UNSET
    customer_alternate_phone: str | Unset = UNSET
    payment_status: str | Unset = UNSET
    total: float | Unset = UNSET
    tax: float | Unset = UNSET
    shipping_method: str | Unset = UNSET
    ship_type: str | Unset = UNSET
    mode_of_transport: str | Unset = UNSET
    rto_risk: str | Unset = UNSET
    expedited: int | Unset = UNSET
    status_code: int | Unset = UNSET
    cod_recieved_hover_text: str | Unset = UNSET
    is_international: int | Unset = UNSET
    purpose_of_shipment: str | Unset = UNSET
    products: list[ListOrdersResponse200DataItemProductsItem] | Unset = UNSET
    activities: list[ListOrdersResponse200DataItemActivitiesItemType0 | str] | Unset = UNSET
    allow_return: int | Unset = UNSET
    is_incomplete: int | Unset = UNSET
    pickup_exception_reason: str | Unset = UNSET
    is_via_indiapost_courier: bool | Unset = UNSET
    escalation_status: str | Unset = UNSET
    escalation_id: int | Unset = UNSET
    others: ListOrdersResponse200DataItemOthers | Unset = UNSET
    package_list: ListOrdersResponse200DataItemPackageList | Unset = UNSET
    pickup_address_detail: ListOrdersResponse200DataItemPickupAddressDetail | Unset = UNSET
    rto_address: ListOrdersResponse200DataItemRtoAddress | Unset = UNSET
    re_escalate: int | Unset = UNSET
    seller_request: str | Unset = UNSET
    is_return: int | Unset = UNSET
    has_calls: bool | Unset = UNSET
    delay_reason: str | Unset = UNSET
    etd_date: str | Unset = UNSET
    out_for_delivery_date: str | Unset = UNSET
    product_quantity: int | Unset = UNSET
    rto_prediction: str | Unset = UNSET
    rto_show: int | Unset = UNSET
    rto_reason: str | Unset = UNSET
    rto_escalate: int | Unset = UNSET
    rto_re_escalate: int | Unset = UNSET
    rto_escalate_history: list[Any] | Unset = UNSET
    rto_escalate_status: str | Unset = UNSET
    rto_edd: str | Unset = UNSET
    zone: str | Unset = UNSET
    delivery_country: str | Unset = UNSET
    other_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    awb_info_portals: list[Any] | Unset = UNSET
    claim_id: int | Unset = UNSET
    show_claim_history: int | Unset = UNSET
    invoice_no: str | Unset = UNSET
    rxp: ListOrdersResponse200DataItemRxp | Unset = UNSET
    edd_remark: str | Unset = UNSET
    is_delayed: str | Unset = UNSET
    is_early: str | Unset = UNSET
    updated_edd_date: str | Unset = UNSET
    allow_edd_history: int | Unset = UNSET
    last_mile_awb_track_url: str | Unset = UNSET
    last_mile_courier_name: str | Unset = UNSET
    channel_name: str | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    customer_name: str | Unset = UNSET
    customer_email: str | Unset = UNSET
    customer_phone: str | Unset = UNSET
    customer_address: str | Unset = UNSET
    customer_address_2: str | Unset = UNSET
    customer_city: str | Unset = UNSET
    customer_state: str | Unset = UNSET
    customer_pincode: str | Unset = UNSET
    customer_country: str | Unset = UNSET
    customer_latitude: str | Unset = UNSET
    customer_longitude: str | Unset = UNSET
    pickup_location: str | Unset = UNSET
    package_instructions: str | Unset = UNSET
    order_type: str | Unset = UNSET
    is_smart_order: int | Unset = UNSET
    sla: str | Unset = UNSET
    return_pickup_data: ListOrdersResponse200DataItemReturnPickupData | Unset = UNSET
    status: str | Unset = UNSET
    eway_bill_number: str | Unset = UNSET
    eway_required: int | Unset = UNSET
    awd_etds: str | Unset = UNSET
    master_status: str | Unset = UNSET
    payment_method: str | Unset = UNSET
    change_payment_mode: int | Unset = UNSET
    document_status: str | Unset = UNSET
    international_b2b: int | Unset = UNSET
    is_order_custom: int | Unset = UNSET
    channel_created_at: str | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    updated_on: str | Unset = UNSET
    pickup_boy_name: str | Unset = UNSET
    pickup_boy_contact_no: str | Unset = UNSET
    shipments: list[ListOrdersResponse200DataItemShipmentsItem] | Unset = UNSET
    cod: int | Unset = UNSET
    errors: list[Any] | Unset = UNSET
    show_escalation_btn: int | Unset = UNSET
    show_escalation_btn_international: int | Unset = UNSET
    pii_removed: int | Unset = UNSET
    allow_multiship: int | Unset = UNSET
    order_tag: str | Unset = UNSET
    sr_tags: list[Any] | Unset = UNSET
    international_order_tag: str | Unset = UNSET
    delay_reason_code: str | Unset = UNSET
    delivered_date: str | Unset = UNSET
    quick_pick: int | Unset = UNSET
    on_hold_reason: str | Unset = UNSET
    on_hold_custom_query: str | Unset = UNSET
    comment: str | Unset = UNSET
    omuni2_enabled: int | Unset = UNSET
    promise_courier_id: int | Unset = UNSET
    is_passthrough: int | Unset = UNSET
    is_allopathic: int | Unset = UNSET
    quick_eligible: int | Unset = UNSET
    assigned_under_stress: int | Unset = UNSET
    currently_under_stressed: int | Unset = UNSET
    awb_data: ListOrdersResponse200DataItemAwbData | Unset = UNSET
    first_out_for_delivery_date: str | Unset = UNSET
    picked_up_date: str | Unset = UNSET
    brand_name: str | Unset = UNSET
    escalation_history: list[Any] | Unset = UNSET
    last_mile_awb: Any | Unset = UNSET
    show_last_mile_label_download: Any | Unset = UNSET
    international_order_type: Any | Unset = UNSET
    engage: Any | Unset = UNSET
    total_dead_weight: Any | Unset = UNSET
    total_volumetric_weight: Any | Unset = UNSET
    total_order_value: Any | Unset = UNSET
    boxes: Any | Unset = UNSET
    is_insurance_opt: Any | Unset = UNSET
    pickup_booked_date: Any | Unset = UNSET
    delivery_delayed: Any | Unset = UNSET
    discount: Any | Unset = UNSET
    is_repeat_customer: Any | Unset = UNSET
    customer_phone_unmasked: Any | Unset = UNSET
    cluster_code: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_orders_response_200_data_item_activities_item_type_0 import ListOrdersResponse200DataItemActivitiesItemType0 # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_awb_data import ListOrdersResponse200DataItemAwbData # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_others import ListOrdersResponse200DataItemOthers # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_package_list import ListOrdersResponse200DataItemPackageList # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_pickup_address_detail import ListOrdersResponse200DataItemPickupAddressDetail # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_products_item import ListOrdersResponse200DataItemProductsItem # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_return_pickup_data import ListOrdersResponse200DataItemReturnPickupData # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_rto_address import ListOrdersResponse200DataItemRtoAddress # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_rxp import ListOrdersResponse200DataItemRxp # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_shipments_item import ListOrdersResponse200DataItemShipmentsItem # noqa: PLC0415
        id = self.id

        channel_id = self.channel_id

        base_channel_code = self.base_channel_code

        customer_alternate_phone = self.customer_alternate_phone

        payment_status = self.payment_status

        total = self.total

        tax = self.tax

        shipping_method = self.shipping_method

        ship_type = self.ship_type

        mode_of_transport = self.mode_of_transport

        rto_risk = self.rto_risk

        expedited = self.expedited

        status_code = self.status_code

        cod_recieved_hover_text = self.cod_recieved_hover_text

        is_international = self.is_international

        purpose_of_shipment = self.purpose_of_shipment

        products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = []
            for products_item_data in self.products:
                products_item = products_item_data.to_dict()
                products.append(products_item)



        activities: list[dict[str, Any] | str] | Unset = UNSET
        if not isinstance(self.activities, Unset):
            activities = []
            for activities_item_data in self.activities:
                activities_item: dict[str, Any] | str
                if isinstance(activities_item_data, ListOrdersResponse200DataItemActivitiesItemType0):
                    activities_item = activities_item_data.to_dict()
                else:
                    activities_item = activities_item_data
                activities.append(activities_item)



        allow_return = self.allow_return

        is_incomplete = self.is_incomplete

        pickup_exception_reason = self.pickup_exception_reason

        is_via_indiapost_courier = self.is_via_indiapost_courier

        escalation_status = self.escalation_status

        escalation_id = self.escalation_id

        others: dict[str, Any] | Unset = UNSET
        if not isinstance(self.others, Unset):
            others = self.others.to_dict()

        package_list: dict[str, Any] | Unset = UNSET
        if not isinstance(self.package_list, Unset):
            package_list = self.package_list.to_dict()

        pickup_address_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pickup_address_detail, Unset):
            pickup_address_detail = self.pickup_address_detail.to_dict()

        rto_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rto_address, Unset):
            rto_address = self.rto_address.to_dict()

        re_escalate = self.re_escalate

        seller_request = self.seller_request

        is_return = self.is_return

        has_calls = self.has_calls

        delay_reason = self.delay_reason

        etd_date = self.etd_date

        out_for_delivery_date = self.out_for_delivery_date

        product_quantity = self.product_quantity

        rto_prediction = self.rto_prediction

        rto_show = self.rto_show

        rto_reason = self.rto_reason

        rto_escalate = self.rto_escalate

        rto_re_escalate = self.rto_re_escalate

        rto_escalate_history: list[Any] | Unset = UNSET
        if not isinstance(self.rto_escalate_history, Unset):
            rto_escalate_history = self.rto_escalate_history



        rto_escalate_status = self.rto_escalate_status

        rto_edd = self.rto_edd

        zone = self.zone

        delivery_country = self.delivery_country

        other_charges = self.other_charges

        giftwrap_charges = self.giftwrap_charges

        awb_info_portals: list[Any] | Unset = UNSET
        if not isinstance(self.awb_info_portals, Unset):
            awb_info_portals = self.awb_info_portals



        claim_id = self.claim_id

        show_claim_history = self.show_claim_history

        invoice_no = self.invoice_no

        rxp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rxp, Unset):
            rxp = self.rxp.to_dict()

        edd_remark = self.edd_remark

        is_delayed = self.is_delayed

        is_early = self.is_early

        updated_edd_date = self.updated_edd_date

        allow_edd_history = self.allow_edd_history

        last_mile_awb_track_url = self.last_mile_awb_track_url

        last_mile_courier_name = self.last_mile_courier_name

        channel_name = self.channel_name

        channel_order_id = self.channel_order_id

        customer_name = self.customer_name

        customer_email = self.customer_email

        customer_phone = self.customer_phone

        customer_address = self.customer_address

        customer_address_2 = self.customer_address_2

        customer_city = self.customer_city

        customer_state = self.customer_state

        customer_pincode = self.customer_pincode

        customer_country = self.customer_country

        customer_latitude = self.customer_latitude

        customer_longitude = self.customer_longitude

        pickup_location = self.pickup_location

        package_instructions = self.package_instructions

        order_type = self.order_type

        is_smart_order = self.is_smart_order

        sla = self.sla

        return_pickup_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_pickup_data, Unset):
            return_pickup_data = self.return_pickup_data.to_dict()

        status = self.status

        eway_bill_number = self.eway_bill_number

        eway_required = self.eway_required

        awd_etds = self.awd_etds

        master_status = self.master_status

        payment_method = self.payment_method

        change_payment_mode = self.change_payment_mode

        document_status = self.document_status

        international_b2b = self.international_b2b

        is_order_custom = self.is_order_custom

        channel_created_at = self.channel_created_at

        created_at = self.created_at

        updated_at = self.updated_at

        updated_on = self.updated_on

        pickup_boy_name = self.pickup_boy_name

        pickup_boy_contact_no = self.pickup_boy_contact_no

        shipments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.shipments, Unset):
            shipments = []
            for shipments_item_data in self.shipments:
                shipments_item = shipments_item_data.to_dict()
                shipments.append(shipments_item)



        cod = self.cod

        errors: list[Any] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors



        show_escalation_btn = self.show_escalation_btn

        show_escalation_btn_international = self.show_escalation_btn_international

        pii_removed = self.pii_removed

        allow_multiship = self.allow_multiship

        order_tag = self.order_tag

        sr_tags: list[Any] | Unset = UNSET
        if not isinstance(self.sr_tags, Unset):
            sr_tags = self.sr_tags



        international_order_tag = self.international_order_tag

        delay_reason_code = self.delay_reason_code

        delivered_date = self.delivered_date

        quick_pick = self.quick_pick

        on_hold_reason = self.on_hold_reason

        on_hold_custom_query = self.on_hold_custom_query

        comment = self.comment

        omuni2_enabled = self.omuni2_enabled

        promise_courier_id = self.promise_courier_id

        is_passthrough = self.is_passthrough

        is_allopathic = self.is_allopathic

        quick_eligible = self.quick_eligible

        assigned_under_stress = self.assigned_under_stress

        currently_under_stressed = self.currently_under_stressed

        awb_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.awb_data, Unset):
            awb_data = self.awb_data.to_dict()

        first_out_for_delivery_date = self.first_out_for_delivery_date

        picked_up_date = self.picked_up_date

        brand_name = self.brand_name

        escalation_history: list[Any] | Unset = UNSET
        if not isinstance(self.escalation_history, Unset):
            escalation_history = self.escalation_history



        last_mile_awb = self.last_mile_awb

        show_last_mile_label_download = self.show_last_mile_label_download

        international_order_type = self.international_order_type

        engage = self.engage

        total_dead_weight = self.total_dead_weight

        total_volumetric_weight = self.total_volumetric_weight

        total_order_value = self.total_order_value

        boxes = self.boxes

        is_insurance_opt = self.is_insurance_opt

        pickup_booked_date = self.pickup_booked_date

        delivery_delayed = self.delivery_delayed

        discount = self.discount

        is_repeat_customer = self.is_repeat_customer

        customer_phone_unmasked = self.customer_phone_unmasked

        cluster_code = self.cluster_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if base_channel_code is not UNSET:
            field_dict["base_channel_code"] = base_channel_code
        if customer_alternate_phone is not UNSET:
            field_dict["customer_alternate_phone"] = customer_alternate_phone
        if payment_status is not UNSET:
            field_dict["payment_status"] = payment_status
        if total is not UNSET:
            field_dict["total"] = total
        if tax is not UNSET:
            field_dict["tax"] = tax
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if ship_type is not UNSET:
            field_dict["ship_type"] = ship_type
        if mode_of_transport is not UNSET:
            field_dict["mode_of_transport"] = mode_of_transport
        if rto_risk is not UNSET:
            field_dict["rto_risk"] = rto_risk
        if expedited is not UNSET:
            field_dict["expedited"] = expedited
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if cod_recieved_hover_text is not UNSET:
            field_dict["cod_recieved_hover_text"] = cod_recieved_hover_text
        if is_international is not UNSET:
            field_dict["is_international"] = is_international
        if purpose_of_shipment is not UNSET:
            field_dict["purpose_of_shipment"] = purpose_of_shipment
        if products is not UNSET:
            field_dict["products"] = products
        if activities is not UNSET:
            field_dict["activities"] = activities
        if allow_return is not UNSET:
            field_dict["allow_return"] = allow_return
        if is_incomplete is not UNSET:
            field_dict["is_incomplete"] = is_incomplete
        if pickup_exception_reason is not UNSET:
            field_dict["pickup_exception_reason"] = pickup_exception_reason
        if is_via_indiapost_courier is not UNSET:
            field_dict["is_via_indiapost_courier"] = is_via_indiapost_courier
        if escalation_status is not UNSET:
            field_dict["escalation_status"] = escalation_status
        if escalation_id is not UNSET:
            field_dict["escalation_id"] = escalation_id
        if others is not UNSET:
            field_dict["others"] = others
        if package_list is not UNSET:
            field_dict["package_list"] = package_list
        if pickup_address_detail is not UNSET:
            field_dict["pickup_address_detail"] = pickup_address_detail
        if rto_address is not UNSET:
            field_dict["rto_address"] = rto_address
        if re_escalate is not UNSET:
            field_dict["re_escalate"] = re_escalate
        if seller_request is not UNSET:
            field_dict["seller_request"] = seller_request
        if is_return is not UNSET:
            field_dict["is_return"] = is_return
        if has_calls is not UNSET:
            field_dict["has_calls"] = has_calls
        if delay_reason is not UNSET:
            field_dict["delay_reason"] = delay_reason
        if etd_date is not UNSET:
            field_dict["etd_date"] = etd_date
        if out_for_delivery_date is not UNSET:
            field_dict["out_for_delivery_date"] = out_for_delivery_date
        if product_quantity is not UNSET:
            field_dict["product_quantity"] = product_quantity
        if rto_prediction is not UNSET:
            field_dict["rto_prediction"] = rto_prediction
        if rto_show is not UNSET:
            field_dict["rto_show"] = rto_show
        if rto_reason is not UNSET:
            field_dict["rto_reason"] = rto_reason
        if rto_escalate is not UNSET:
            field_dict["rto_escalate"] = rto_escalate
        if rto_re_escalate is not UNSET:
            field_dict["rto_re_escalate"] = rto_re_escalate
        if rto_escalate_history is not UNSET:
            field_dict["rto_escalate_history"] = rto_escalate_history
        if rto_escalate_status is not UNSET:
            field_dict["rto_escalate_status"] = rto_escalate_status
        if rto_edd is not UNSET:
            field_dict["rto_edd"] = rto_edd
        if zone is not UNSET:
            field_dict["zone"] = zone
        if delivery_country is not UNSET:
            field_dict["delivery_country"] = delivery_country
        if other_charges is not UNSET:
            field_dict["other_charges"] = other_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if awb_info_portals is not UNSET:
            field_dict["awb_info_portals"] = awb_info_portals
        if claim_id is not UNSET:
            field_dict["claim_id"] = claim_id
        if show_claim_history is not UNSET:
            field_dict["show_claim_history"] = show_claim_history
        if invoice_no is not UNSET:
            field_dict["invoice_no"] = invoice_no
        if rxp is not UNSET:
            field_dict["rxp"] = rxp
        if edd_remark is not UNSET:
            field_dict["edd_remark"] = edd_remark
        if is_delayed is not UNSET:
            field_dict["is_delayed"] = is_delayed
        if is_early is not UNSET:
            field_dict["is_early"] = is_early
        if updated_edd_date is not UNSET:
            field_dict["updated_edd_date"] = updated_edd_date
        if allow_edd_history is not UNSET:
            field_dict["allowEddHistory"] = allow_edd_history
        if last_mile_awb_track_url is not UNSET:
            field_dict["last_mile_awb_track_url"] = last_mile_awb_track_url
        if last_mile_courier_name is not UNSET:
            field_dict["last_mile_courier_name"] = last_mile_courier_name
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name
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
        if customer_latitude is not UNSET:
            field_dict["customer_latitude"] = customer_latitude
        if customer_longitude is not UNSET:
            field_dict["customer_longitude"] = customer_longitude
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if package_instructions is not UNSET:
            field_dict["package_instructions"] = package_instructions
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if is_smart_order is not UNSET:
            field_dict["is_smart_order"] = is_smart_order
        if sla is not UNSET:
            field_dict["sla"] = sla
        if return_pickup_data is not UNSET:
            field_dict["return_pickup_data"] = return_pickup_data
        if status is not UNSET:
            field_dict["status"] = status
        if eway_bill_number is not UNSET:
            field_dict["eway_bill_number"] = eway_bill_number
        if eway_required is not UNSET:
            field_dict["eway_required"] = eway_required
        if awd_etds is not UNSET:
            field_dict["awd_etds"] = awd_etds
        if master_status is not UNSET:
            field_dict["master_status"] = master_status
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if change_payment_mode is not UNSET:
            field_dict["change_payment_mode"] = change_payment_mode
        if document_status is not UNSET:
            field_dict["document_status"] = document_status
        if international_b2b is not UNSET:
            field_dict["international_b2b"] = international_b2b
        if is_order_custom is not UNSET:
            field_dict["is_order_custom"] = is_order_custom
        if channel_created_at is not UNSET:
            field_dict["channel_created_at"] = channel_created_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if updated_on is not UNSET:
            field_dict["updated_on"] = updated_on
        if pickup_boy_name is not UNSET:
            field_dict["pickup_boy_name"] = pickup_boy_name
        if pickup_boy_contact_no is not UNSET:
            field_dict["pickup_boy_contact_no"] = pickup_boy_contact_no
        if shipments is not UNSET:
            field_dict["shipments"] = shipments
        if cod is not UNSET:
            field_dict["cod"] = cod
        if errors is not UNSET:
            field_dict["errors"] = errors
        if show_escalation_btn is not UNSET:
            field_dict["show_escalation_btn"] = show_escalation_btn
        if show_escalation_btn_international is not UNSET:
            field_dict["show_escalation_btn_international"] = show_escalation_btn_international
        if pii_removed is not UNSET:
            field_dict["pii_removed"] = pii_removed
        if allow_multiship is not UNSET:
            field_dict["allow_multiship"] = allow_multiship
        if order_tag is not UNSET:
            field_dict["order_tag"] = order_tag
        if sr_tags is not UNSET:
            field_dict["sr_tags"] = sr_tags
        if international_order_tag is not UNSET:
            field_dict["international_order_tag"] = international_order_tag
        if delay_reason_code is not UNSET:
            field_dict["delay_reason_code"] = delay_reason_code
        if delivered_date is not UNSET:
            field_dict["delivered_date"] = delivered_date
        if quick_pick is not UNSET:
            field_dict["quick_pick"] = quick_pick
        if on_hold_reason is not UNSET:
            field_dict["on_hold_reason"] = on_hold_reason
        if on_hold_custom_query is not UNSET:
            field_dict["on_hold_custom_query"] = on_hold_custom_query
        if comment is not UNSET:
            field_dict["comment"] = comment
        if omuni2_enabled is not UNSET:
            field_dict["omuni2_enabled"] = omuni2_enabled
        if promise_courier_id is not UNSET:
            field_dict["promise_courier_id"] = promise_courier_id
        if is_passthrough is not UNSET:
            field_dict["is_passthrough"] = is_passthrough
        if is_allopathic is not UNSET:
            field_dict["is_allopathic"] = is_allopathic
        if quick_eligible is not UNSET:
            field_dict["quick_eligible"] = quick_eligible
        if assigned_under_stress is not UNSET:
            field_dict["assigned_under_stress"] = assigned_under_stress
        if currently_under_stressed is not UNSET:
            field_dict["currently_under_stressed"] = currently_under_stressed
        if awb_data is not UNSET:
            field_dict["awb_data"] = awb_data
        if first_out_for_delivery_date is not UNSET:
            field_dict["first_out_for_delivery_date"] = first_out_for_delivery_date
        if picked_up_date is not UNSET:
            field_dict["picked_up_date"] = picked_up_date
        if brand_name is not UNSET:
            field_dict["brand_name"] = brand_name
        if escalation_history is not UNSET:
            field_dict["escalation_history"] = escalation_history
        if last_mile_awb is not UNSET:
            field_dict["last_mile_awb"] = last_mile_awb
        if show_last_mile_label_download is not UNSET:
            field_dict["show_last_mile_label_download"] = show_last_mile_label_download
        if international_order_type is not UNSET:
            field_dict["international_order_type"] = international_order_type
        if engage is not UNSET:
            field_dict["engage"] = engage
        if total_dead_weight is not UNSET:
            field_dict["total_dead_weight"] = total_dead_weight
        if total_volumetric_weight is not UNSET:
            field_dict["total_volumetric_weight"] = total_volumetric_weight
        if total_order_value is not UNSET:
            field_dict["total_order_value"] = total_order_value
        if boxes is not UNSET:
            field_dict["boxes"] = boxes
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if pickup_booked_date is not UNSET:
            field_dict["pickup_booked_date"] = pickup_booked_date
        if delivery_delayed is not UNSET:
            field_dict["delivery_delayed"] = delivery_delayed
        if discount is not UNSET:
            field_dict["discount"] = discount
        if is_repeat_customer is not UNSET:
            field_dict["is_repeat_customer"] = is_repeat_customer
        if customer_phone_unmasked is not UNSET:
            field_dict["customer_phone_unmasked"] = customer_phone_unmasked
        if cluster_code is not UNSET:
            field_dict["cluster_code"] = cluster_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_orders_response_200_data_item_activities_item_type_0 import ListOrdersResponse200DataItemActivitiesItemType0 # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_awb_data import ListOrdersResponse200DataItemAwbData # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_others import ListOrdersResponse200DataItemOthers # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_package_list import ListOrdersResponse200DataItemPackageList # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_pickup_address_detail import ListOrdersResponse200DataItemPickupAddressDetail # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_products_item import ListOrdersResponse200DataItemProductsItem # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_return_pickup_data import ListOrdersResponse200DataItemReturnPickupData # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_rto_address import ListOrdersResponse200DataItemRtoAddress # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_rxp import ListOrdersResponse200DataItemRxp # noqa: PLC0415
        from ..models.list_orders_response_200_data_item_shipments_item import ListOrdersResponse200DataItemShipmentsItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        base_channel_code = d.pop("base_channel_code", UNSET)

        customer_alternate_phone = d.pop("customer_alternate_phone", UNSET)

        payment_status = d.pop("payment_status", UNSET)

        total = d.pop("total", UNSET)

        tax = d.pop("tax", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        ship_type = d.pop("ship_type", UNSET)

        mode_of_transport = d.pop("mode_of_transport", UNSET)

        rto_risk = d.pop("rto_risk", UNSET)

        expedited = d.pop("expedited", UNSET)

        status_code = d.pop("status_code", UNSET)

        cod_recieved_hover_text = d.pop("cod_recieved_hover_text", UNSET)

        is_international = d.pop("is_international", UNSET)

        purpose_of_shipment = d.pop("purpose_of_shipment", UNSET)

        _products = d.pop("products", UNSET)
        products: list[ListOrdersResponse200DataItemProductsItem] | Unset = UNSET
        if _products is not UNSET:
            products = []
            for products_item_data in _products:
                products_item = ListOrdersResponse200DataItemProductsItem.from_dict(products_item_data)



                products.append(products_item)


        _activities = d.pop("activities", UNSET)
        activities: list[ListOrdersResponse200DataItemActivitiesItemType0 | str] | Unset = UNSET
        if _activities is not UNSET:
            activities = []
            for activities_item_data in _activities:
                def _parse_activities_item(data: object) -> ListOrdersResponse200DataItemActivitiesItemType0 | str:
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        activities_item_type_0 = ListOrdersResponse200DataItemActivitiesItemType0.from_dict(data)



                        return activities_item_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(ListOrdersResponse200DataItemActivitiesItemType0 | str, data)

                activities_item = _parse_activities_item(activities_item_data)

                activities.append(activities_item)


        allow_return = d.pop("allow_return", UNSET)

        is_incomplete = d.pop("is_incomplete", UNSET)

        pickup_exception_reason = d.pop("pickup_exception_reason", UNSET)

        is_via_indiapost_courier = d.pop("is_via_indiapost_courier", UNSET)

        escalation_status = d.pop("escalation_status", UNSET)

        escalation_id = d.pop("escalation_id", UNSET)

        _others = d.pop("others", UNSET)
        others: ListOrdersResponse200DataItemOthers | Unset
        if isinstance(_others,  Unset):
            others = UNSET
        else:
            others = ListOrdersResponse200DataItemOthers.from_dict(_others)




        _package_list = d.pop("package_list", UNSET)
        package_list: ListOrdersResponse200DataItemPackageList | Unset
        if isinstance(_package_list,  Unset):
            package_list = UNSET
        else:
            package_list = ListOrdersResponse200DataItemPackageList.from_dict(_package_list)




        _pickup_address_detail = d.pop("pickup_address_detail", UNSET)
        pickup_address_detail: ListOrdersResponse200DataItemPickupAddressDetail | Unset
        if isinstance(_pickup_address_detail,  Unset):
            pickup_address_detail = UNSET
        else:
            pickup_address_detail = ListOrdersResponse200DataItemPickupAddressDetail.from_dict(_pickup_address_detail)




        _rto_address = d.pop("rto_address", UNSET)
        rto_address: ListOrdersResponse200DataItemRtoAddress | Unset
        if isinstance(_rto_address,  Unset):
            rto_address = UNSET
        else:
            rto_address = ListOrdersResponse200DataItemRtoAddress.from_dict(_rto_address)




        re_escalate = d.pop("re_escalate", UNSET)

        seller_request = d.pop("seller_request", UNSET)

        is_return = d.pop("is_return", UNSET)

        has_calls = d.pop("has_calls", UNSET)

        delay_reason = d.pop("delay_reason", UNSET)

        etd_date = d.pop("etd_date", UNSET)

        out_for_delivery_date = d.pop("out_for_delivery_date", UNSET)

        product_quantity = d.pop("product_quantity", UNSET)

        rto_prediction = d.pop("rto_prediction", UNSET)

        rto_show = d.pop("rto_show", UNSET)

        rto_reason = d.pop("rto_reason", UNSET)

        rto_escalate = d.pop("rto_escalate", UNSET)

        rto_re_escalate = d.pop("rto_re_escalate", UNSET)

        rto_escalate_history = cast(list[Any], d.pop("rto_escalate_history", UNSET))


        rto_escalate_status = d.pop("rto_escalate_status", UNSET)

        rto_edd = d.pop("rto_edd", UNSET)

        zone = d.pop("zone", UNSET)

        delivery_country = d.pop("delivery_country", UNSET)

        other_charges = d.pop("other_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        awb_info_portals = cast(list[Any], d.pop("awb_info_portals", UNSET))


        claim_id = d.pop("claim_id", UNSET)

        show_claim_history = d.pop("show_claim_history", UNSET)

        invoice_no = d.pop("invoice_no", UNSET)

        _rxp = d.pop("rxp", UNSET)
        rxp: ListOrdersResponse200DataItemRxp | Unset
        if isinstance(_rxp,  Unset):
            rxp = UNSET
        else:
            rxp = ListOrdersResponse200DataItemRxp.from_dict(_rxp)




        edd_remark = d.pop("edd_remark", UNSET)

        is_delayed = d.pop("is_delayed", UNSET)

        is_early = d.pop("is_early", UNSET)

        updated_edd_date = d.pop("updated_edd_date", UNSET)

        allow_edd_history = d.pop("allowEddHistory", UNSET)

        last_mile_awb_track_url = d.pop("last_mile_awb_track_url", UNSET)

        last_mile_courier_name = d.pop("last_mile_courier_name", UNSET)

        channel_name = d.pop("channel_name", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        customer_name = d.pop("customer_name", UNSET)

        customer_email = d.pop("customer_email", UNSET)

        customer_phone = d.pop("customer_phone", UNSET)

        customer_address = d.pop("customer_address", UNSET)

        customer_address_2 = d.pop("customer_address_2", UNSET)

        customer_city = d.pop("customer_city", UNSET)

        customer_state = d.pop("customer_state", UNSET)

        customer_pincode = d.pop("customer_pincode", UNSET)

        customer_country = d.pop("customer_country", UNSET)

        customer_latitude = d.pop("customer_latitude", UNSET)

        customer_longitude = d.pop("customer_longitude", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        package_instructions = d.pop("package_instructions", UNSET)

        order_type = d.pop("order_type", UNSET)

        is_smart_order = d.pop("is_smart_order", UNSET)

        sla = d.pop("sla", UNSET)

        _return_pickup_data = d.pop("return_pickup_data", UNSET)
        return_pickup_data: ListOrdersResponse200DataItemReturnPickupData | Unset
        if isinstance(_return_pickup_data,  Unset):
            return_pickup_data = UNSET
        else:
            return_pickup_data = ListOrdersResponse200DataItemReturnPickupData.from_dict(_return_pickup_data)




        status = d.pop("status", UNSET)

        eway_bill_number = d.pop("eway_bill_number", UNSET)

        eway_required = d.pop("eway_required", UNSET)

        awd_etds = d.pop("awd_etds", UNSET)

        master_status = d.pop("master_status", UNSET)

        payment_method = d.pop("payment_method", UNSET)

        change_payment_mode = d.pop("change_payment_mode", UNSET)

        document_status = d.pop("document_status", UNSET)

        international_b2b = d.pop("international_b2b", UNSET)

        is_order_custom = d.pop("is_order_custom", UNSET)

        channel_created_at = d.pop("channel_created_at", UNSET)

        created_at = d.pop("created_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        updated_on = d.pop("updated_on", UNSET)

        pickup_boy_name = d.pop("pickup_boy_name", UNSET)

        pickup_boy_contact_no = d.pop("pickup_boy_contact_no", UNSET)

        _shipments = d.pop("shipments", UNSET)
        shipments: list[ListOrdersResponse200DataItemShipmentsItem] | Unset = UNSET
        if _shipments is not UNSET:
            shipments = []
            for shipments_item_data in _shipments:
                shipments_item = ListOrdersResponse200DataItemShipmentsItem.from_dict(shipments_item_data)



                shipments.append(shipments_item)


        cod = d.pop("cod", UNSET)

        errors = cast(list[Any], d.pop("errors", UNSET))


        show_escalation_btn = d.pop("show_escalation_btn", UNSET)

        show_escalation_btn_international = d.pop("show_escalation_btn_international", UNSET)

        pii_removed = d.pop("pii_removed", UNSET)

        allow_multiship = d.pop("allow_multiship", UNSET)

        order_tag = d.pop("order_tag", UNSET)

        sr_tags = cast(list[Any], d.pop("sr_tags", UNSET))


        international_order_tag = d.pop("international_order_tag", UNSET)

        delay_reason_code = d.pop("delay_reason_code", UNSET)

        delivered_date = d.pop("delivered_date", UNSET)

        quick_pick = d.pop("quick_pick", UNSET)

        on_hold_reason = d.pop("on_hold_reason", UNSET)

        on_hold_custom_query = d.pop("on_hold_custom_query", UNSET)

        comment = d.pop("comment", UNSET)

        omuni2_enabled = d.pop("omuni2_enabled", UNSET)

        promise_courier_id = d.pop("promise_courier_id", UNSET)

        is_passthrough = d.pop("is_passthrough", UNSET)

        is_allopathic = d.pop("is_allopathic", UNSET)

        quick_eligible = d.pop("quick_eligible", UNSET)

        assigned_under_stress = d.pop("assigned_under_stress", UNSET)

        currently_under_stressed = d.pop("currently_under_stressed", UNSET)

        _awb_data = d.pop("awb_data", UNSET)
        awb_data: ListOrdersResponse200DataItemAwbData | Unset
        if isinstance(_awb_data,  Unset):
            awb_data = UNSET
        else:
            awb_data = ListOrdersResponse200DataItemAwbData.from_dict(_awb_data)




        first_out_for_delivery_date = d.pop("first_out_for_delivery_date", UNSET)

        picked_up_date = d.pop("picked_up_date", UNSET)

        brand_name = d.pop("brand_name", UNSET)

        escalation_history = cast(list[Any], d.pop("escalation_history", UNSET))


        last_mile_awb = d.pop("last_mile_awb", UNSET)

        show_last_mile_label_download = d.pop("show_last_mile_label_download", UNSET)

        international_order_type = d.pop("international_order_type", UNSET)

        engage = d.pop("engage", UNSET)

        total_dead_weight = d.pop("total_dead_weight", UNSET)

        total_volumetric_weight = d.pop("total_volumetric_weight", UNSET)

        total_order_value = d.pop("total_order_value", UNSET)

        boxes = d.pop("boxes", UNSET)

        is_insurance_opt = d.pop("is_insurance_opt", UNSET)

        pickup_booked_date = d.pop("pickup_booked_date", UNSET)

        delivery_delayed = d.pop("delivery_delayed", UNSET)

        discount = d.pop("discount", UNSET)

        is_repeat_customer = d.pop("is_repeat_customer", UNSET)

        customer_phone_unmasked = d.pop("customer_phone_unmasked", UNSET)

        cluster_code = d.pop("cluster_code", UNSET)

        list_orders_response_200_data_item = cls(
            id=id,
            channel_id=channel_id,
            base_channel_code=base_channel_code,
            customer_alternate_phone=customer_alternate_phone,
            payment_status=payment_status,
            total=total,
            tax=tax,
            shipping_method=shipping_method,
            ship_type=ship_type,
            mode_of_transport=mode_of_transport,
            rto_risk=rto_risk,
            expedited=expedited,
            status_code=status_code,
            cod_recieved_hover_text=cod_recieved_hover_text,
            is_international=is_international,
            purpose_of_shipment=purpose_of_shipment,
            products=products,
            activities=activities,
            allow_return=allow_return,
            is_incomplete=is_incomplete,
            pickup_exception_reason=pickup_exception_reason,
            is_via_indiapost_courier=is_via_indiapost_courier,
            escalation_status=escalation_status,
            escalation_id=escalation_id,
            others=others,
            package_list=package_list,
            pickup_address_detail=pickup_address_detail,
            rto_address=rto_address,
            re_escalate=re_escalate,
            seller_request=seller_request,
            is_return=is_return,
            has_calls=has_calls,
            delay_reason=delay_reason,
            etd_date=etd_date,
            out_for_delivery_date=out_for_delivery_date,
            product_quantity=product_quantity,
            rto_prediction=rto_prediction,
            rto_show=rto_show,
            rto_reason=rto_reason,
            rto_escalate=rto_escalate,
            rto_re_escalate=rto_re_escalate,
            rto_escalate_history=rto_escalate_history,
            rto_escalate_status=rto_escalate_status,
            rto_edd=rto_edd,
            zone=zone,
            delivery_country=delivery_country,
            other_charges=other_charges,
            giftwrap_charges=giftwrap_charges,
            awb_info_portals=awb_info_portals,
            claim_id=claim_id,
            show_claim_history=show_claim_history,
            invoice_no=invoice_no,
            rxp=rxp,
            edd_remark=edd_remark,
            is_delayed=is_delayed,
            is_early=is_early,
            updated_edd_date=updated_edd_date,
            allow_edd_history=allow_edd_history,
            last_mile_awb_track_url=last_mile_awb_track_url,
            last_mile_courier_name=last_mile_courier_name,
            channel_name=channel_name,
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
            customer_latitude=customer_latitude,
            customer_longitude=customer_longitude,
            pickup_location=pickup_location,
            package_instructions=package_instructions,
            order_type=order_type,
            is_smart_order=is_smart_order,
            sla=sla,
            return_pickup_data=return_pickup_data,
            status=status,
            eway_bill_number=eway_bill_number,
            eway_required=eway_required,
            awd_etds=awd_etds,
            master_status=master_status,
            payment_method=payment_method,
            change_payment_mode=change_payment_mode,
            document_status=document_status,
            international_b2b=international_b2b,
            is_order_custom=is_order_custom,
            channel_created_at=channel_created_at,
            created_at=created_at,
            updated_at=updated_at,
            updated_on=updated_on,
            pickup_boy_name=pickup_boy_name,
            pickup_boy_contact_no=pickup_boy_contact_no,
            shipments=shipments,
            cod=cod,
            errors=errors,
            show_escalation_btn=show_escalation_btn,
            show_escalation_btn_international=show_escalation_btn_international,
            pii_removed=pii_removed,
            allow_multiship=allow_multiship,
            order_tag=order_tag,
            sr_tags=sr_tags,
            international_order_tag=international_order_tag,
            delay_reason_code=delay_reason_code,
            delivered_date=delivered_date,
            quick_pick=quick_pick,
            on_hold_reason=on_hold_reason,
            on_hold_custom_query=on_hold_custom_query,
            comment=comment,
            omuni2_enabled=omuni2_enabled,
            promise_courier_id=promise_courier_id,
            is_passthrough=is_passthrough,
            is_allopathic=is_allopathic,
            quick_eligible=quick_eligible,
            assigned_under_stress=assigned_under_stress,
            currently_under_stressed=currently_under_stressed,
            awb_data=awb_data,
            first_out_for_delivery_date=first_out_for_delivery_date,
            picked_up_date=picked_up_date,
            brand_name=brand_name,
            escalation_history=escalation_history,
            last_mile_awb=last_mile_awb,
            show_last_mile_label_download=show_last_mile_label_download,
            international_order_type=international_order_type,
            engage=engage,
            total_dead_weight=total_dead_weight,
            total_volumetric_weight=total_volumetric_weight,
            total_order_value=total_order_value,
            boxes=boxes,
            is_insurance_opt=is_insurance_opt,
            pickup_booked_date=pickup_booked_date,
            delivery_delayed=delivery_delayed,
            discount=discount,
            is_repeat_customer=is_repeat_customer,
            customer_phone_unmasked=customer_phone_unmasked,
            cluster_code=cluster_code,
        )


        list_orders_response_200_data_item.additional_properties = d
        return list_orders_response_200_data_item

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
