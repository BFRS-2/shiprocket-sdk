from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.track_international_orders_response_200_data_item_activities_item_type_0 import TrackInternationalOrdersResponse200DataItemActivitiesItemType0
  from ..models.track_international_orders_response_200_data_item_awb_info_portals import TrackInternationalOrdersResponse200DataItemAwbInfoPortals
  from ..models.track_international_orders_response_200_data_item_awd_etds_type_0_item import TrackInternationalOrdersResponse200DataItemAwdEtdsType0Item
  from ..models.track_international_orders_response_200_data_item_errors_type_0 import TrackInternationalOrdersResponse200DataItemErrorsType0
  from ..models.track_international_orders_response_200_data_item_on_hold_custom_query_item import TrackInternationalOrdersResponse200DataItemOnHoldCustomQueryItem
  from ..models.track_international_orders_response_200_data_item_others import TrackInternationalOrdersResponse200DataItemOthers
  from ..models.track_international_orders_response_200_data_item_package_list import TrackInternationalOrdersResponse200DataItemPackageList
  from ..models.track_international_orders_response_200_data_item_pickup_address_detail import TrackInternationalOrdersResponse200DataItemPickupAddressDetail
  from ..models.track_international_orders_response_200_data_item_products_item import TrackInternationalOrdersResponse200DataItemProductsItem
  from ..models.track_international_orders_response_200_data_item_return_pickup_data import TrackInternationalOrdersResponse200DataItemReturnPickupData
  from ..models.track_international_orders_response_200_data_item_rto_address_type_0 import TrackInternationalOrdersResponse200DataItemRtoAddressType0
  from ..models.track_international_orders_response_200_data_item_rto_prediction import TrackInternationalOrdersResponse200DataItemRtoPrediction
  from ..models.track_international_orders_response_200_data_item_rxp import TrackInternationalOrdersResponse200DataItemRxp
  from ..models.track_international_orders_response_200_data_item_seller_request import TrackInternationalOrdersResponse200DataItemSellerRequest
  from ..models.track_international_orders_response_200_data_item_shipments_item import TrackInternationalOrdersResponse200DataItemShipmentsItem
  from ..models.track_international_orders_response_200_data_item_sr_tags_item import TrackInternationalOrdersResponse200DataItemSrTagsItem





T = TypeVar("T", bound="TrackInternationalOrdersResponse200DataItem")



@_attrs_define
class TrackInternationalOrdersResponse200DataItem:
    """ 
        Attributes:
            id (int | Unset): Shiprocket order ID.
            channel_id (int | Unset): Sales channel ID the order came from.
            channel_name (str | Unset): Display name of the store/channel; '' when the channel relation is empty.
            base_channel_code (str | Unset): Base channel code (e.g. marketplace identifier); '' when unknown.
            channel_order_id (str | Unset): Order ID on the source channel; suffixed with _<dup-1> for duplicated orders.
            customer_name (str | Unset): Customer name from the order; 'Not Available' when empty, masked on accounts with
                customer-data masking.
            customer_email (str | Unset): Customer email. May be masked depending on your account settings.
            customer_phone (str | Unset): Masked customer phone number; forced to xxxxxxxxxx for herbal sub-users.
            customer_address (str | Unset): Customer address line 1. May be masked depending on your account settings.
            customer_address_2 (str | Unset): Customer address line 2. May be masked depending on your account settings.
            customer_city (str | Unset):
            customer_state (str | Unset):
            customer_pincode (str | Unset):
            customer_country (str | Unset):
            customer_latitude (None | str | Unset): Saved with the order; null when absent.
            customer_longitude (None | str | Unset): Saved with the order; null when absent.
            customer_alternate_phone (str | Unset): Masked alternate billing phone.
            pickup_location (str | Unset): Pickup location code.
            package_instructions (None | str | Unset):
            order_type (str | Unset):
            payment_status (str | Unset):
            total (float | Unset): Order total.
            tax (float | Unset):
            sla (str | Unset): Formatted SLA.
            shipping_method (str | Unset):
            expedited (int | Unset):
            status (str | Unset): Human-readable order status (accounts for shipment sub_status).
            status_code (int | Unset): Numeric order status code.
            awd_etds (list[TrackInternationalOrdersResponse200DataItemAwdEtdsType0Item] | None | Unset): AWB ETD records for
                the primary shipment.
            master_status (str | Unset): Master-order status label.
            payment_method (str | Unset): Payment method, 'N/A' when unset.
            change_payment_mode (bool | Unset): Whether the seller may switch the payment mode on this order.
            is_international (int | Unset):
            purpose_of_shipment (str | Unset):
            channel_created_at (str | Unset): Channel creation timestamp formatted 'j M Y, h:i A'.
            created_at (str | Unset): Formatted 'j M Y, h:i A'.
            updated_at (str | Unset): Formatted 'j M Y, h:i A'.
            pickup_boy_name (str | Unset):
            pickup_boy_contact_no (str | Unset):
            products (list[TrackInternationalOrdersResponse200DataItemProductsItem] | Unset):
            shipments (list[TrackInternationalOrdersResponse200DataItemShipmentsItem] | Unset): Shipment records for the
                order, including AWB and courier details.
            cod (int | Unset): 1 when the payment method is COD.
            activities (list[str | TrackInternationalOrdersResponse200DataItemActivitiesItemType0] | Unset): Order activity
                log.
            allow_return (int | Unset): 1 for delivered domestic orders eligible for a return.
            is_incomplete (int | Unset):
            errors (list[Any] | TrackInternationalOrdersResponse200DataItemErrorsType0 | Unset): Decoded order error
                payload.
            pickup_exception_reason (str | Unset):
            rto_prediction (TrackInternationalOrdersResponse200DataItemRtoPrediction | Unset):
            show_escalation_btn (int | Unset):
            escalation_status (str | Unset):
            pii_removed (int | Unset):
            allow_multiship (int | Unset):
            others (TrackInternationalOrdersResponse200DataItemOthers | Unset): Additional order details merged with the
                billing details; phone fields masked.
            package_list (TrackInternationalOrdersResponse200DataItemPackageList | Unset): Package suggestions for the
                order.
            pickup_address_detail (TrackInternationalOrdersResponse200DataItemPickupAddressDetail | Unset):
            rto_address (list[Any] | TrackInternationalOrdersResponse200DataItemRtoAddressType0 | Unset):
            re_escalate (int | Unset):
            seller_request (TrackInternationalOrdersResponse200DataItemSellerRequest | Unset):
            order_tag (list[str] | Unset):
            last_mile_awb (str | Unset): Last-mile AWB number when a last-mile leg exists; null otherwise.
            show_last_mile_label_download (int | Unset): Whether the last-mile label download action is available; defaults
                to 1.
            last_mile_awb_track_url (str | Unset): Courier tracking URL for the last-mile AWB; null when absent.
            last_mile_courier_name (str | Unset): Last-mile courier name; null when absent.
            is_smart_order (bool | Unset): True when WAC insurance auto-secure was force-enabled on the order.
            ship_type (str | Unset): Courier ship type from the courier stash.
            mode_of_transport (str | Unset):
            rto_risk (str | Unset):
            return_pickup_data (TrackInternationalOrdersResponse200DataItemReturnPickupData | Unset):
            eway_bill_number (str | Unset):
            eway_required (bool | Unset):
            cod_recieved_hover_text (str | Unset):
            document_status (int | Unset): Whether all international documents are approved.
            international_b2b (str | Unset):
            international_order_type (str | Unset): International order type saved with the order; '' when absent.
            is_order_custom (str | Unset):
            updated_on (str | Unset): Formatted 'j M Y, h:i A'.
            is_via_indiapost_courier (bool | Unset):
            show_escalation_btn_international (int | Unset):
            escalation_id (int | Unset):
            sr_tags (list[TrackInternationalOrdersResponse200DataItemSrTagsItem] | Unset):
            international_order_tag (list[str] | Unset):
            has_calls (bool | Unset):
            delay_reason (str | Unset):
            delay_reason_code (str | Unset):
            etd_date (str | Unset):
            out_for_delivery_date (str | Unset):
            delivered_date (str | Unset):
            product_quantity (int | Unset):
            rto_show (bool | Unset):
            rto_reason (str | Unset):
            rto_escalate (int | Unset):
            rto_re_escalate (int | Unset):
            rto_escalate_history (int | Unset):
            rto_escalate_status (str | Unset):
            rto_edd (str | Unset):
            zone (str | Unset):
            delivery_country (str | Unset):
            quick_pick (str | Unset):
            other_charges (float | Unset): Defaults to 0.00 when empty.
            giftwrap_charges (float | Unset): Defaults to 0.00 when empty.
            discount (float | Unset): round(abs(discount), 2); 0.00 when empty.
            on_hold_reason (str | Unset):
            on_hold_custom_query (list[TrackInternationalOrdersResponse200DataItemOnHoldCustomQueryItem] | Unset):
            comment (str | Unset):
            awb_info_portals (TrackInternationalOrdersResponse200DataItemAwbInfoPortals | Unset):
            claim_id (int | Unset):
            show_claim_history (bool | Unset):
            omuni2_enabled (int | Unset):
            invoice_no (str | Unset):
            promise_courier_id (int | Unset):
            is_passthrough (bool | Unset):
            is_allopathic (bool | Unset):
            quick_eligible (bool | Unset):
            rxp (TrackInternationalOrdersResponse200DataItemRxp | Unset):
            assigned_under_stress (int | Unset):
            currently_under_stressed (bool | Unset):
     """

    id: int | Unset = UNSET
    channel_id: int | Unset = UNSET
    channel_name: str | Unset = UNSET
    base_channel_code: str | Unset = UNSET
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
    customer_latitude: None | str | Unset = UNSET
    customer_longitude: None | str | Unset = UNSET
    customer_alternate_phone: str | Unset = UNSET
    pickup_location: str | Unset = UNSET
    package_instructions: None | str | Unset = UNSET
    order_type: str | Unset = UNSET
    payment_status: str | Unset = UNSET
    total: float | Unset = UNSET
    tax: float | Unset = UNSET
    sla: str | Unset = UNSET
    shipping_method: str | Unset = UNSET
    expedited: int | Unset = UNSET
    status: str | Unset = UNSET
    status_code: int | Unset = UNSET
    awd_etds: list[TrackInternationalOrdersResponse200DataItemAwdEtdsType0Item] | None | Unset = UNSET
    master_status: str | Unset = UNSET
    payment_method: str | Unset = UNSET
    change_payment_mode: bool | Unset = UNSET
    is_international: int | Unset = UNSET
    purpose_of_shipment: str | Unset = UNSET
    channel_created_at: str | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    pickup_boy_name: str | Unset = UNSET
    pickup_boy_contact_no: str | Unset = UNSET
    products: list[TrackInternationalOrdersResponse200DataItemProductsItem] | Unset = UNSET
    shipments: list[TrackInternationalOrdersResponse200DataItemShipmentsItem] | Unset = UNSET
    cod: int | Unset = UNSET
    activities: list[str | TrackInternationalOrdersResponse200DataItemActivitiesItemType0] | Unset = UNSET
    allow_return: int | Unset = UNSET
    is_incomplete: int | Unset = UNSET
    errors: list[Any] | TrackInternationalOrdersResponse200DataItemErrorsType0 | Unset = UNSET
    pickup_exception_reason: str | Unset = UNSET
    rto_prediction: TrackInternationalOrdersResponse200DataItemRtoPrediction | Unset = UNSET
    show_escalation_btn: int | Unset = UNSET
    escalation_status: str | Unset = UNSET
    pii_removed: int | Unset = UNSET
    allow_multiship: int | Unset = UNSET
    others: TrackInternationalOrdersResponse200DataItemOthers | Unset = UNSET
    package_list: TrackInternationalOrdersResponse200DataItemPackageList | Unset = UNSET
    pickup_address_detail: TrackInternationalOrdersResponse200DataItemPickupAddressDetail | Unset = UNSET
    rto_address: list[Any] | TrackInternationalOrdersResponse200DataItemRtoAddressType0 | Unset = UNSET
    re_escalate: int | Unset = UNSET
    seller_request: TrackInternationalOrdersResponse200DataItemSellerRequest | Unset = UNSET
    order_tag: list[str] | Unset = UNSET
    last_mile_awb: str | Unset = UNSET
    show_last_mile_label_download: int | Unset = UNSET
    last_mile_awb_track_url: str | Unset = UNSET
    last_mile_courier_name: str | Unset = UNSET
    is_smart_order: bool | Unset = UNSET
    ship_type: str | Unset = UNSET
    mode_of_transport: str | Unset = UNSET
    rto_risk: str | Unset = UNSET
    return_pickup_data: TrackInternationalOrdersResponse200DataItemReturnPickupData | Unset = UNSET
    eway_bill_number: str | Unset = UNSET
    eway_required: bool | Unset = UNSET
    cod_recieved_hover_text: str | Unset = UNSET
    document_status: int | Unset = UNSET
    international_b2b: str | Unset = UNSET
    international_order_type: str | Unset = UNSET
    is_order_custom: str | Unset = UNSET
    updated_on: str | Unset = UNSET
    is_via_indiapost_courier: bool | Unset = UNSET
    show_escalation_btn_international: int | Unset = UNSET
    escalation_id: int | Unset = UNSET
    sr_tags: list[TrackInternationalOrdersResponse200DataItemSrTagsItem] | Unset = UNSET
    international_order_tag: list[str] | Unset = UNSET
    has_calls: bool | Unset = UNSET
    delay_reason: str | Unset = UNSET
    delay_reason_code: str | Unset = UNSET
    etd_date: str | Unset = UNSET
    out_for_delivery_date: str | Unset = UNSET
    delivered_date: str | Unset = UNSET
    product_quantity: int | Unset = UNSET
    rto_show: bool | Unset = UNSET
    rto_reason: str | Unset = UNSET
    rto_escalate: int | Unset = UNSET
    rto_re_escalate: int | Unset = UNSET
    rto_escalate_history: int | Unset = UNSET
    rto_escalate_status: str | Unset = UNSET
    rto_edd: str | Unset = UNSET
    zone: str | Unset = UNSET
    delivery_country: str | Unset = UNSET
    quick_pick: str | Unset = UNSET
    other_charges: float | Unset = UNSET
    giftwrap_charges: float | Unset = UNSET
    discount: float | Unset = UNSET
    on_hold_reason: str | Unset = UNSET
    on_hold_custom_query: list[TrackInternationalOrdersResponse200DataItemOnHoldCustomQueryItem] | Unset = UNSET
    comment: str | Unset = UNSET
    awb_info_portals: TrackInternationalOrdersResponse200DataItemAwbInfoPortals | Unset = UNSET
    claim_id: int | Unset = UNSET
    show_claim_history: bool | Unset = UNSET
    omuni2_enabled: int | Unset = UNSET
    invoice_no: str | Unset = UNSET
    promise_courier_id: int | Unset = UNSET
    is_passthrough: bool | Unset = UNSET
    is_allopathic: bool | Unset = UNSET
    quick_eligible: bool | Unset = UNSET
    rxp: TrackInternationalOrdersResponse200DataItemRxp | Unset = UNSET
    assigned_under_stress: int | Unset = UNSET
    currently_under_stressed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.track_international_orders_response_200_data_item_activities_item_type_0 import TrackInternationalOrdersResponse200DataItemActivitiesItemType0 # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_awb_info_portals import TrackInternationalOrdersResponse200DataItemAwbInfoPortals # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_awd_etds_type_0_item import TrackInternationalOrdersResponse200DataItemAwdEtdsType0Item # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_errors_type_0 import TrackInternationalOrdersResponse200DataItemErrorsType0 # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_on_hold_custom_query_item import TrackInternationalOrdersResponse200DataItemOnHoldCustomQueryItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_others import TrackInternationalOrdersResponse200DataItemOthers # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_package_list import TrackInternationalOrdersResponse200DataItemPackageList # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_pickup_address_detail import TrackInternationalOrdersResponse200DataItemPickupAddressDetail # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_products_item import TrackInternationalOrdersResponse200DataItemProductsItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_return_pickup_data import TrackInternationalOrdersResponse200DataItemReturnPickupData # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_rto_address_type_0 import TrackInternationalOrdersResponse200DataItemRtoAddressType0 # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_rto_prediction import TrackInternationalOrdersResponse200DataItemRtoPrediction # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_rxp import TrackInternationalOrdersResponse200DataItemRxp # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_seller_request import TrackInternationalOrdersResponse200DataItemSellerRequest # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_shipments_item import TrackInternationalOrdersResponse200DataItemShipmentsItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_sr_tags_item import TrackInternationalOrdersResponse200DataItemSrTagsItem # noqa: PLC0415
        id = self.id

        channel_id = self.channel_id

        channel_name = self.channel_name

        base_channel_code = self.base_channel_code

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

        customer_latitude: None | str | Unset
        if isinstance(self.customer_latitude, Unset):
            customer_latitude = UNSET
        else:
            customer_latitude = self.customer_latitude

        customer_longitude: None | str | Unset
        if isinstance(self.customer_longitude, Unset):
            customer_longitude = UNSET
        else:
            customer_longitude = self.customer_longitude

        customer_alternate_phone = self.customer_alternate_phone

        pickup_location = self.pickup_location

        package_instructions: None | str | Unset
        if isinstance(self.package_instructions, Unset):
            package_instructions = UNSET
        else:
            package_instructions = self.package_instructions

        order_type = self.order_type

        payment_status = self.payment_status

        total = self.total

        tax = self.tax

        sla = self.sla

        shipping_method = self.shipping_method

        expedited = self.expedited

        status = self.status

        status_code = self.status_code

        awd_etds: list[dict[str, Any]] | None | Unset
        if isinstance(self.awd_etds, Unset):
            awd_etds = UNSET
        elif isinstance(self.awd_etds, list):
            awd_etds = []
            for awd_etds_type_0_item_data in self.awd_etds:
                awd_etds_type_0_item = awd_etds_type_0_item_data.to_dict()
                awd_etds.append(awd_etds_type_0_item)


        else:
            awd_etds = self.awd_etds

        master_status = self.master_status

        payment_method = self.payment_method

        change_payment_mode = self.change_payment_mode

        is_international = self.is_international

        purpose_of_shipment = self.purpose_of_shipment

        channel_created_at = self.channel_created_at

        created_at = self.created_at

        updated_at = self.updated_at

        pickup_boy_name = self.pickup_boy_name

        pickup_boy_contact_no = self.pickup_boy_contact_no

        products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = []
            for products_item_data in self.products:
                products_item = products_item_data.to_dict()
                products.append(products_item)



        shipments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.shipments, Unset):
            shipments = []
            for shipments_item_data in self.shipments:
                shipments_item = shipments_item_data.to_dict()
                shipments.append(shipments_item)



        cod = self.cod

        activities: list[dict[str, Any] | str] | Unset = UNSET
        if not isinstance(self.activities, Unset):
            activities = []
            for activities_item_data in self.activities:
                activities_item: dict[str, Any] | str
                if isinstance(activities_item_data, TrackInternationalOrdersResponse200DataItemActivitiesItemType0):
                    activities_item = activities_item_data.to_dict()
                else:
                    activities_item = activities_item_data
                activities.append(activities_item)



        allow_return = self.allow_return

        is_incomplete = self.is_incomplete

        errors: dict[str, Any] | list[Any] | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, TrackInternationalOrdersResponse200DataItemErrorsType0):
            errors = self.errors.to_dict()
        else:
            errors = self.errors




        pickup_exception_reason = self.pickup_exception_reason

        rto_prediction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rto_prediction, Unset):
            rto_prediction = self.rto_prediction.to_dict()

        show_escalation_btn = self.show_escalation_btn

        escalation_status = self.escalation_status

        pii_removed = self.pii_removed

        allow_multiship = self.allow_multiship

        others: dict[str, Any] | Unset = UNSET
        if not isinstance(self.others, Unset):
            others = self.others.to_dict()

        package_list: dict[str, Any] | Unset = UNSET
        if not isinstance(self.package_list, Unset):
            package_list = self.package_list.to_dict()

        pickup_address_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pickup_address_detail, Unset):
            pickup_address_detail = self.pickup_address_detail.to_dict()

        rto_address: dict[str, Any] | list[Any] | Unset
        if isinstance(self.rto_address, Unset):
            rto_address = UNSET
        elif isinstance(self.rto_address, TrackInternationalOrdersResponse200DataItemRtoAddressType0):
            rto_address = self.rto_address.to_dict()
        else:
            rto_address = self.rto_address




        re_escalate = self.re_escalate

        seller_request: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seller_request, Unset):
            seller_request = self.seller_request.to_dict()

        order_tag: list[str] | Unset = UNSET
        if not isinstance(self.order_tag, Unset):
            order_tag = self.order_tag



        last_mile_awb = self.last_mile_awb

        show_last_mile_label_download = self.show_last_mile_label_download

        last_mile_awb_track_url = self.last_mile_awb_track_url

        last_mile_courier_name = self.last_mile_courier_name

        is_smart_order = self.is_smart_order

        ship_type = self.ship_type

        mode_of_transport = self.mode_of_transport

        rto_risk = self.rto_risk

        return_pickup_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_pickup_data, Unset):
            return_pickup_data = self.return_pickup_data.to_dict()

        eway_bill_number = self.eway_bill_number

        eway_required = self.eway_required

        cod_recieved_hover_text = self.cod_recieved_hover_text

        document_status = self.document_status

        international_b2b = self.international_b2b

        international_order_type = self.international_order_type

        is_order_custom = self.is_order_custom

        updated_on = self.updated_on

        is_via_indiapost_courier = self.is_via_indiapost_courier

        show_escalation_btn_international = self.show_escalation_btn_international

        escalation_id = self.escalation_id

        sr_tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sr_tags, Unset):
            sr_tags = []
            for sr_tags_item_data in self.sr_tags:
                sr_tags_item = sr_tags_item_data.to_dict()
                sr_tags.append(sr_tags_item)



        international_order_tag: list[str] | Unset = UNSET
        if not isinstance(self.international_order_tag, Unset):
            international_order_tag = self.international_order_tag



        has_calls = self.has_calls

        delay_reason = self.delay_reason

        delay_reason_code = self.delay_reason_code

        etd_date = self.etd_date

        out_for_delivery_date = self.out_for_delivery_date

        delivered_date = self.delivered_date

        product_quantity = self.product_quantity

        rto_show = self.rto_show

        rto_reason = self.rto_reason

        rto_escalate = self.rto_escalate

        rto_re_escalate = self.rto_re_escalate

        rto_escalate_history = self.rto_escalate_history

        rto_escalate_status = self.rto_escalate_status

        rto_edd = self.rto_edd

        zone = self.zone

        delivery_country = self.delivery_country

        quick_pick = self.quick_pick

        other_charges = self.other_charges

        giftwrap_charges = self.giftwrap_charges

        discount = self.discount

        on_hold_reason = self.on_hold_reason

        on_hold_custom_query: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.on_hold_custom_query, Unset):
            on_hold_custom_query = []
            for on_hold_custom_query_item_data in self.on_hold_custom_query:
                on_hold_custom_query_item = on_hold_custom_query_item_data.to_dict()
                on_hold_custom_query.append(on_hold_custom_query_item)



        comment = self.comment

        awb_info_portals: dict[str, Any] | Unset = UNSET
        if not isinstance(self.awb_info_portals, Unset):
            awb_info_portals = self.awb_info_portals.to_dict()

        claim_id = self.claim_id

        show_claim_history = self.show_claim_history

        omuni2_enabled = self.omuni2_enabled

        invoice_no = self.invoice_no

        promise_courier_id = self.promise_courier_id

        is_passthrough = self.is_passthrough

        is_allopathic = self.is_allopathic

        quick_eligible = self.quick_eligible

        rxp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rxp, Unset):
            rxp = self.rxp.to_dict()

        assigned_under_stress = self.assigned_under_stress

        currently_under_stressed = self.currently_under_stressed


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
        if customer_alternate_phone is not UNSET:
            field_dict["customer_alternate_phone"] = customer_alternate_phone
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if package_instructions is not UNSET:
            field_dict["package_instructions"] = package_instructions
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if payment_status is not UNSET:
            field_dict["payment_status"] = payment_status
        if total is not UNSET:
            field_dict["total"] = total
        if tax is not UNSET:
            field_dict["tax"] = tax
        if sla is not UNSET:
            field_dict["sla"] = sla
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if expedited is not UNSET:
            field_dict["expedited"] = expedited
        if status is not UNSET:
            field_dict["status"] = status
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if awd_etds is not UNSET:
            field_dict["awd_etds"] = awd_etds
        if master_status is not UNSET:
            field_dict["master_status"] = master_status
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if change_payment_mode is not UNSET:
            field_dict["change_payment_mode"] = change_payment_mode
        if is_international is not UNSET:
            field_dict["is_international"] = is_international
        if purpose_of_shipment is not UNSET:
            field_dict["purpose_of_shipment"] = purpose_of_shipment
        if channel_created_at is not UNSET:
            field_dict["channel_created_at"] = channel_created_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if pickup_boy_name is not UNSET:
            field_dict["pickup_boy_name"] = pickup_boy_name
        if pickup_boy_contact_no is not UNSET:
            field_dict["pickup_boy_contact_no"] = pickup_boy_contact_no
        if products is not UNSET:
            field_dict["products"] = products
        if shipments is not UNSET:
            field_dict["shipments"] = shipments
        if cod is not UNSET:
            field_dict["cod"] = cod
        if activities is not UNSET:
            field_dict["activities"] = activities
        if allow_return is not UNSET:
            field_dict["allow_return"] = allow_return
        if is_incomplete is not UNSET:
            field_dict["is_incomplete"] = is_incomplete
        if errors is not UNSET:
            field_dict["errors"] = errors
        if pickup_exception_reason is not UNSET:
            field_dict["pickup_exception_reason"] = pickup_exception_reason
        if rto_prediction is not UNSET:
            field_dict["rto_prediction"] = rto_prediction
        if show_escalation_btn is not UNSET:
            field_dict["show_escalation_btn"] = show_escalation_btn
        if escalation_status is not UNSET:
            field_dict["escalation_status"] = escalation_status
        if pii_removed is not UNSET:
            field_dict["pii_removed"] = pii_removed
        if allow_multiship is not UNSET:
            field_dict["allow_multiship"] = allow_multiship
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
        if order_tag is not UNSET:
            field_dict["order_tag"] = order_tag
        if last_mile_awb is not UNSET:
            field_dict["last_mile_awb"] = last_mile_awb
        if show_last_mile_label_download is not UNSET:
            field_dict["show_last_mile_label_download"] = show_last_mile_label_download
        if last_mile_awb_track_url is not UNSET:
            field_dict["last_mile_awb_track_url"] = last_mile_awb_track_url
        if last_mile_courier_name is not UNSET:
            field_dict["last_mile_courier_name"] = last_mile_courier_name
        if is_smart_order is not UNSET:
            field_dict["is_smart_order"] = is_smart_order
        if ship_type is not UNSET:
            field_dict["ship_type"] = ship_type
        if mode_of_transport is not UNSET:
            field_dict["mode_of_transport"] = mode_of_transport
        if rto_risk is not UNSET:
            field_dict["rto_risk"] = rto_risk
        if return_pickup_data is not UNSET:
            field_dict["return_pickup_data"] = return_pickup_data
        if eway_bill_number is not UNSET:
            field_dict["eway_bill_number"] = eway_bill_number
        if eway_required is not UNSET:
            field_dict["eway_required"] = eway_required
        if cod_recieved_hover_text is not UNSET:
            field_dict["cod_recieved_hover_text"] = cod_recieved_hover_text
        if document_status is not UNSET:
            field_dict["document_status"] = document_status
        if international_b2b is not UNSET:
            field_dict["international_b2b"] = international_b2b
        if international_order_type is not UNSET:
            field_dict["international_order_type"] = international_order_type
        if is_order_custom is not UNSET:
            field_dict["is_order_custom"] = is_order_custom
        if updated_on is not UNSET:
            field_dict["updated_on"] = updated_on
        if is_via_indiapost_courier is not UNSET:
            field_dict["is_via_indiapost_courier"] = is_via_indiapost_courier
        if show_escalation_btn_international is not UNSET:
            field_dict["show_escalation_btn_international"] = show_escalation_btn_international
        if escalation_id is not UNSET:
            field_dict["escalation_id"] = escalation_id
        if sr_tags is not UNSET:
            field_dict["sr_tags"] = sr_tags
        if international_order_tag is not UNSET:
            field_dict["international_order_tag"] = international_order_tag
        if has_calls is not UNSET:
            field_dict["has_calls"] = has_calls
        if delay_reason is not UNSET:
            field_dict["delay_reason"] = delay_reason
        if delay_reason_code is not UNSET:
            field_dict["delay_reason_code"] = delay_reason_code
        if etd_date is not UNSET:
            field_dict["etd_date"] = etd_date
        if out_for_delivery_date is not UNSET:
            field_dict["out_for_delivery_date"] = out_for_delivery_date
        if delivered_date is not UNSET:
            field_dict["delivered_date"] = delivered_date
        if product_quantity is not UNSET:
            field_dict["product_quantity"] = product_quantity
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
        if quick_pick is not UNSET:
            field_dict["quick_pick"] = quick_pick
        if other_charges is not UNSET:
            field_dict["other_charges"] = other_charges
        if giftwrap_charges is not UNSET:
            field_dict["giftwrap_charges"] = giftwrap_charges
        if discount is not UNSET:
            field_dict["discount"] = discount
        if on_hold_reason is not UNSET:
            field_dict["on_hold_reason"] = on_hold_reason
        if on_hold_custom_query is not UNSET:
            field_dict["on_hold_custom_query"] = on_hold_custom_query
        if comment is not UNSET:
            field_dict["comment"] = comment
        if awb_info_portals is not UNSET:
            field_dict["awb_info_portals"] = awb_info_portals
        if claim_id is not UNSET:
            field_dict["claim_id"] = claim_id
        if show_claim_history is not UNSET:
            field_dict["show_claim_history"] = show_claim_history
        if omuni2_enabled is not UNSET:
            field_dict["omuni2_enabled"] = omuni2_enabled
        if invoice_no is not UNSET:
            field_dict["invoice_no"] = invoice_no
        if promise_courier_id is not UNSET:
            field_dict["promise_courier_id"] = promise_courier_id
        if is_passthrough is not UNSET:
            field_dict["is_passthrough"] = is_passthrough
        if is_allopathic is not UNSET:
            field_dict["is_allopathic"] = is_allopathic
        if quick_eligible is not UNSET:
            field_dict["quick_eligible"] = quick_eligible
        if rxp is not UNSET:
            field_dict["rxp"] = rxp
        if assigned_under_stress is not UNSET:
            field_dict["assigned_under_stress"] = assigned_under_stress
        if currently_under_stressed is not UNSET:
            field_dict["currently_under_stressed"] = currently_under_stressed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.track_international_orders_response_200_data_item_activities_item_type_0 import TrackInternationalOrdersResponse200DataItemActivitiesItemType0 # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_awb_info_portals import TrackInternationalOrdersResponse200DataItemAwbInfoPortals # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_awd_etds_type_0_item import TrackInternationalOrdersResponse200DataItemAwdEtdsType0Item # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_errors_type_0 import TrackInternationalOrdersResponse200DataItemErrorsType0 # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_on_hold_custom_query_item import TrackInternationalOrdersResponse200DataItemOnHoldCustomQueryItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_others import TrackInternationalOrdersResponse200DataItemOthers # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_package_list import TrackInternationalOrdersResponse200DataItemPackageList # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_pickup_address_detail import TrackInternationalOrdersResponse200DataItemPickupAddressDetail # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_products_item import TrackInternationalOrdersResponse200DataItemProductsItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_return_pickup_data import TrackInternationalOrdersResponse200DataItemReturnPickupData # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_rto_address_type_0 import TrackInternationalOrdersResponse200DataItemRtoAddressType0 # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_rto_prediction import TrackInternationalOrdersResponse200DataItemRtoPrediction # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_rxp import TrackInternationalOrdersResponse200DataItemRxp # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_seller_request import TrackInternationalOrdersResponse200DataItemSellerRequest # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_shipments_item import TrackInternationalOrdersResponse200DataItemShipmentsItem # noqa: PLC0415
        from ..models.track_international_orders_response_200_data_item_sr_tags_item import TrackInternationalOrdersResponse200DataItemSrTagsItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        channel_name = d.pop("channel_name", UNSET)

        base_channel_code = d.pop("base_channel_code", UNSET)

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

        def _parse_customer_latitude(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_latitude = _parse_customer_latitude(d.pop("customer_latitude", UNSET))


        def _parse_customer_longitude(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_longitude = _parse_customer_longitude(d.pop("customer_longitude", UNSET))


        customer_alternate_phone = d.pop("customer_alternate_phone", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        def _parse_package_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_instructions = _parse_package_instructions(d.pop("package_instructions", UNSET))


        order_type = d.pop("order_type", UNSET)

        payment_status = d.pop("payment_status", UNSET)

        total = d.pop("total", UNSET)

        tax = d.pop("tax", UNSET)

        sla = d.pop("sla", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        expedited = d.pop("expedited", UNSET)

        status = d.pop("status", UNSET)

        status_code = d.pop("status_code", UNSET)

        def _parse_awd_etds(data: object) -> list[TrackInternationalOrdersResponse200DataItemAwdEtdsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                awd_etds_type_0 = []
                _awd_etds_type_0 = data
                for awd_etds_type_0_item_data in (_awd_etds_type_0):
                    awd_etds_type_0_item = TrackInternationalOrdersResponse200DataItemAwdEtdsType0Item.from_dict(awd_etds_type_0_item_data)



                    awd_etds_type_0.append(awd_etds_type_0_item)

                return awd_etds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TrackInternationalOrdersResponse200DataItemAwdEtdsType0Item] | None | Unset, data)

        awd_etds = _parse_awd_etds(d.pop("awd_etds", UNSET))


        master_status = d.pop("master_status", UNSET)

        payment_method = d.pop("payment_method", UNSET)

        change_payment_mode = d.pop("change_payment_mode", UNSET)

        is_international = d.pop("is_international", UNSET)

        purpose_of_shipment = d.pop("purpose_of_shipment", UNSET)

        channel_created_at = d.pop("channel_created_at", UNSET)

        created_at = d.pop("created_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        pickup_boy_name = d.pop("pickup_boy_name", UNSET)

        pickup_boy_contact_no = d.pop("pickup_boy_contact_no", UNSET)

        _products = d.pop("products", UNSET)
        products: list[TrackInternationalOrdersResponse200DataItemProductsItem] | Unset = UNSET
        if _products is not UNSET:
            products = []
            for products_item_data in _products:
                products_item = TrackInternationalOrdersResponse200DataItemProductsItem.from_dict(products_item_data)



                products.append(products_item)


        _shipments = d.pop("shipments", UNSET)
        shipments: list[TrackInternationalOrdersResponse200DataItemShipmentsItem] | Unset = UNSET
        if _shipments is not UNSET:
            shipments = []
            for shipments_item_data in _shipments:
                shipments_item = TrackInternationalOrdersResponse200DataItemShipmentsItem.from_dict(shipments_item_data)



                shipments.append(shipments_item)


        cod = d.pop("cod", UNSET)

        _activities = d.pop("activities", UNSET)
        activities: list[str | TrackInternationalOrdersResponse200DataItemActivitiesItemType0] | Unset = UNSET
        if _activities is not UNSET:
            activities = []
            for activities_item_data in _activities:
                def _parse_activities_item(data: object) -> str | TrackInternationalOrdersResponse200DataItemActivitiesItemType0:
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        activities_item_type_0 = TrackInternationalOrdersResponse200DataItemActivitiesItemType0.from_dict(data)



                        return activities_item_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(str | TrackInternationalOrdersResponse200DataItemActivitiesItemType0, data)

                activities_item = _parse_activities_item(activities_item_data)

                activities.append(activities_item)


        allow_return = d.pop("allow_return", UNSET)

        is_incomplete = d.pop("is_incomplete", UNSET)

        def _parse_errors(data: object) -> list[Any] | TrackInternationalOrdersResponse200DataItemErrorsType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                errors_type_0 = TrackInternationalOrdersResponse200DataItemErrorsType0.from_dict(data)



                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            errors_type_1 = cast(list[Any], data)

            return errors_type_1

        errors = _parse_errors(d.pop("errors", UNSET))


        pickup_exception_reason = d.pop("pickup_exception_reason", UNSET)

        _rto_prediction = d.pop("rto_prediction", UNSET)
        rto_prediction: TrackInternationalOrdersResponse200DataItemRtoPrediction | Unset
        if isinstance(_rto_prediction,  Unset):
            rto_prediction = UNSET
        else:
            rto_prediction = TrackInternationalOrdersResponse200DataItemRtoPrediction.from_dict(_rto_prediction)




        show_escalation_btn = d.pop("show_escalation_btn", UNSET)

        escalation_status = d.pop("escalation_status", UNSET)

        pii_removed = d.pop("pii_removed", UNSET)

        allow_multiship = d.pop("allow_multiship", UNSET)

        _others = d.pop("others", UNSET)
        others: TrackInternationalOrdersResponse200DataItemOthers | Unset
        if isinstance(_others,  Unset):
            others = UNSET
        else:
            others = TrackInternationalOrdersResponse200DataItemOthers.from_dict(_others)




        _package_list = d.pop("package_list", UNSET)
        package_list: TrackInternationalOrdersResponse200DataItemPackageList | Unset
        if isinstance(_package_list,  Unset):
            package_list = UNSET
        else:
            package_list = TrackInternationalOrdersResponse200DataItemPackageList.from_dict(_package_list)




        _pickup_address_detail = d.pop("pickup_address_detail", UNSET)
        pickup_address_detail: TrackInternationalOrdersResponse200DataItemPickupAddressDetail | Unset
        if isinstance(_pickup_address_detail,  Unset):
            pickup_address_detail = UNSET
        else:
            pickup_address_detail = TrackInternationalOrdersResponse200DataItemPickupAddressDetail.from_dict(_pickup_address_detail)




        def _parse_rto_address(data: object) -> list[Any] | TrackInternationalOrdersResponse200DataItemRtoAddressType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rto_address_type_0 = TrackInternationalOrdersResponse200DataItemRtoAddressType0.from_dict(data)



                return rto_address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            rto_address_type_1 = cast(list[Any], data)

            return rto_address_type_1

        rto_address = _parse_rto_address(d.pop("rto_address", UNSET))


        re_escalate = d.pop("re_escalate", UNSET)

        _seller_request = d.pop("seller_request", UNSET)
        seller_request: TrackInternationalOrdersResponse200DataItemSellerRequest | Unset
        if isinstance(_seller_request,  Unset):
            seller_request = UNSET
        else:
            seller_request = TrackInternationalOrdersResponse200DataItemSellerRequest.from_dict(_seller_request)




        order_tag = cast(list[str], d.pop("order_tag", UNSET))


        last_mile_awb = d.pop("last_mile_awb", UNSET)

        show_last_mile_label_download = d.pop("show_last_mile_label_download", UNSET)

        last_mile_awb_track_url = d.pop("last_mile_awb_track_url", UNSET)

        last_mile_courier_name = d.pop("last_mile_courier_name", UNSET)

        is_smart_order = d.pop("is_smart_order", UNSET)

        ship_type = d.pop("ship_type", UNSET)

        mode_of_transport = d.pop("mode_of_transport", UNSET)

        rto_risk = d.pop("rto_risk", UNSET)

        _return_pickup_data = d.pop("return_pickup_data", UNSET)
        return_pickup_data: TrackInternationalOrdersResponse200DataItemReturnPickupData | Unset
        if isinstance(_return_pickup_data,  Unset):
            return_pickup_data = UNSET
        else:
            return_pickup_data = TrackInternationalOrdersResponse200DataItemReturnPickupData.from_dict(_return_pickup_data)




        eway_bill_number = d.pop("eway_bill_number", UNSET)

        eway_required = d.pop("eway_required", UNSET)

        cod_recieved_hover_text = d.pop("cod_recieved_hover_text", UNSET)

        document_status = d.pop("document_status", UNSET)

        international_b2b = d.pop("international_b2b", UNSET)

        international_order_type = d.pop("international_order_type", UNSET)

        is_order_custom = d.pop("is_order_custom", UNSET)

        updated_on = d.pop("updated_on", UNSET)

        is_via_indiapost_courier = d.pop("is_via_indiapost_courier", UNSET)

        show_escalation_btn_international = d.pop("show_escalation_btn_international", UNSET)

        escalation_id = d.pop("escalation_id", UNSET)

        _sr_tags = d.pop("sr_tags", UNSET)
        sr_tags: list[TrackInternationalOrdersResponse200DataItemSrTagsItem] | Unset = UNSET
        if _sr_tags is not UNSET:
            sr_tags = []
            for sr_tags_item_data in _sr_tags:
                sr_tags_item = TrackInternationalOrdersResponse200DataItemSrTagsItem.from_dict(sr_tags_item_data)



                sr_tags.append(sr_tags_item)


        international_order_tag = cast(list[str], d.pop("international_order_tag", UNSET))


        has_calls = d.pop("has_calls", UNSET)

        delay_reason = d.pop("delay_reason", UNSET)

        delay_reason_code = d.pop("delay_reason_code", UNSET)

        etd_date = d.pop("etd_date", UNSET)

        out_for_delivery_date = d.pop("out_for_delivery_date", UNSET)

        delivered_date = d.pop("delivered_date", UNSET)

        product_quantity = d.pop("product_quantity", UNSET)

        rto_show = d.pop("rto_show", UNSET)

        rto_reason = d.pop("rto_reason", UNSET)

        rto_escalate = d.pop("rto_escalate", UNSET)

        rto_re_escalate = d.pop("rto_re_escalate", UNSET)

        rto_escalate_history = d.pop("rto_escalate_history", UNSET)

        rto_escalate_status = d.pop("rto_escalate_status", UNSET)

        rto_edd = d.pop("rto_edd", UNSET)

        zone = d.pop("zone", UNSET)

        delivery_country = d.pop("delivery_country", UNSET)

        quick_pick = d.pop("quick_pick", UNSET)

        other_charges = d.pop("other_charges", UNSET)

        giftwrap_charges = d.pop("giftwrap_charges", UNSET)

        discount = d.pop("discount", UNSET)

        on_hold_reason = d.pop("on_hold_reason", UNSET)

        _on_hold_custom_query = d.pop("on_hold_custom_query", UNSET)
        on_hold_custom_query: list[TrackInternationalOrdersResponse200DataItemOnHoldCustomQueryItem] | Unset = UNSET
        if _on_hold_custom_query is not UNSET:
            on_hold_custom_query = []
            for on_hold_custom_query_item_data in _on_hold_custom_query:
                on_hold_custom_query_item = TrackInternationalOrdersResponse200DataItemOnHoldCustomQueryItem.from_dict(on_hold_custom_query_item_data)



                on_hold_custom_query.append(on_hold_custom_query_item)


        comment = d.pop("comment", UNSET)

        _awb_info_portals = d.pop("awb_info_portals", UNSET)
        awb_info_portals: TrackInternationalOrdersResponse200DataItemAwbInfoPortals | Unset
        if isinstance(_awb_info_portals,  Unset):
            awb_info_portals = UNSET
        else:
            awb_info_portals = TrackInternationalOrdersResponse200DataItemAwbInfoPortals.from_dict(_awb_info_portals)




        claim_id = d.pop("claim_id", UNSET)

        show_claim_history = d.pop("show_claim_history", UNSET)

        omuni2_enabled = d.pop("omuni2_enabled", UNSET)

        invoice_no = d.pop("invoice_no", UNSET)

        promise_courier_id = d.pop("promise_courier_id", UNSET)

        is_passthrough = d.pop("is_passthrough", UNSET)

        is_allopathic = d.pop("is_allopathic", UNSET)

        quick_eligible = d.pop("quick_eligible", UNSET)

        _rxp = d.pop("rxp", UNSET)
        rxp: TrackInternationalOrdersResponse200DataItemRxp | Unset
        if isinstance(_rxp,  Unset):
            rxp = UNSET
        else:
            rxp = TrackInternationalOrdersResponse200DataItemRxp.from_dict(_rxp)




        assigned_under_stress = d.pop("assigned_under_stress", UNSET)

        currently_under_stressed = d.pop("currently_under_stressed", UNSET)

        track_international_orders_response_200_data_item = cls(
            id=id,
            channel_id=channel_id,
            channel_name=channel_name,
            base_channel_code=base_channel_code,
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
            customer_alternate_phone=customer_alternate_phone,
            pickup_location=pickup_location,
            package_instructions=package_instructions,
            order_type=order_type,
            payment_status=payment_status,
            total=total,
            tax=tax,
            sla=sla,
            shipping_method=shipping_method,
            expedited=expedited,
            status=status,
            status_code=status_code,
            awd_etds=awd_etds,
            master_status=master_status,
            payment_method=payment_method,
            change_payment_mode=change_payment_mode,
            is_international=is_international,
            purpose_of_shipment=purpose_of_shipment,
            channel_created_at=channel_created_at,
            created_at=created_at,
            updated_at=updated_at,
            pickup_boy_name=pickup_boy_name,
            pickup_boy_contact_no=pickup_boy_contact_no,
            products=products,
            shipments=shipments,
            cod=cod,
            activities=activities,
            allow_return=allow_return,
            is_incomplete=is_incomplete,
            errors=errors,
            pickup_exception_reason=pickup_exception_reason,
            rto_prediction=rto_prediction,
            show_escalation_btn=show_escalation_btn,
            escalation_status=escalation_status,
            pii_removed=pii_removed,
            allow_multiship=allow_multiship,
            others=others,
            package_list=package_list,
            pickup_address_detail=pickup_address_detail,
            rto_address=rto_address,
            re_escalate=re_escalate,
            seller_request=seller_request,
            order_tag=order_tag,
            last_mile_awb=last_mile_awb,
            show_last_mile_label_download=show_last_mile_label_download,
            last_mile_awb_track_url=last_mile_awb_track_url,
            last_mile_courier_name=last_mile_courier_name,
            is_smart_order=is_smart_order,
            ship_type=ship_type,
            mode_of_transport=mode_of_transport,
            rto_risk=rto_risk,
            return_pickup_data=return_pickup_data,
            eway_bill_number=eway_bill_number,
            eway_required=eway_required,
            cod_recieved_hover_text=cod_recieved_hover_text,
            document_status=document_status,
            international_b2b=international_b2b,
            international_order_type=international_order_type,
            is_order_custom=is_order_custom,
            updated_on=updated_on,
            is_via_indiapost_courier=is_via_indiapost_courier,
            show_escalation_btn_international=show_escalation_btn_international,
            escalation_id=escalation_id,
            sr_tags=sr_tags,
            international_order_tag=international_order_tag,
            has_calls=has_calls,
            delay_reason=delay_reason,
            delay_reason_code=delay_reason_code,
            etd_date=etd_date,
            out_for_delivery_date=out_for_delivery_date,
            delivered_date=delivered_date,
            product_quantity=product_quantity,
            rto_show=rto_show,
            rto_reason=rto_reason,
            rto_escalate=rto_escalate,
            rto_re_escalate=rto_re_escalate,
            rto_escalate_history=rto_escalate_history,
            rto_escalate_status=rto_escalate_status,
            rto_edd=rto_edd,
            zone=zone,
            delivery_country=delivery_country,
            quick_pick=quick_pick,
            other_charges=other_charges,
            giftwrap_charges=giftwrap_charges,
            discount=discount,
            on_hold_reason=on_hold_reason,
            on_hold_custom_query=on_hold_custom_query,
            comment=comment,
            awb_info_portals=awb_info_portals,
            claim_id=claim_id,
            show_claim_history=show_claim_history,
            omuni2_enabled=omuni2_enabled,
            invoice_no=invoice_no,
            promise_courier_id=promise_courier_id,
            is_passthrough=is_passthrough,
            is_allopathic=is_allopathic,
            quick_eligible=quick_eligible,
            rxp=rxp,
            assigned_under_stress=assigned_under_stress,
            currently_under_stressed=currently_under_stressed,
        )


        track_international_orders_response_200_data_item.additional_properties = d
        return track_international_orders_response_200_data_item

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
