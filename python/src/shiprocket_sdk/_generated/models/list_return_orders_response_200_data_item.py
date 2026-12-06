from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_return_orders_response_200_data_item_extra_info import ListReturnOrdersResponse200DataItemExtraInfo
  from ..models.list_return_orders_response_200_data_item_products_item import ListReturnOrdersResponse200DataItemProductsItem
  from ..models.list_return_orders_response_200_data_item_qc_settings_item import ListReturnOrdersResponse200DataItemQcSettingsItem
  from ..models.list_return_orders_response_200_data_item_refund_detail import ListReturnOrdersResponse200DataItemRefundDetail
  from ..models.list_return_orders_response_200_data_item_seller_request_type_0 import ListReturnOrdersResponse200DataItemSellerRequestType0
  from ..models.list_return_orders_response_200_data_item_shipments_item import ListReturnOrdersResponse200DataItemShipmentsItem
  from ..models.return_delivery_address import ReturnDeliveryAddress
  from ..models.return_pickup_address import ReturnPickupAddress





T = TypeVar("T", bound="ListReturnOrdersResponse200DataItem")



@_attrs_define
class ListReturnOrdersResponse200DataItem:
    """ 
        Attributes:
            id (int | Unset):
            channel_id (int | Unset):
            channel_name (str | Unset):
            base_channel_code (str | Unset):
            channel_order_id (str | Unset):
            customer_name (str | Unset):
            customer_email (str | Unset):
            customer_phone (str | Unset): Masked phone number
            customer_pincode (str | Unset):
            pickup_code (str | Unset):
            pickup_location (str | Unset):
            payment_status (str | Unset):
            total (float | str | Unset):
            expedited (int | Unset):
            sla (str | Unset):
            shipping_method (str | Unset):
            status (str | Unset): Human readable order status
            status_code (int | Unset):
            payment_method (str | Unset):
            is_international (int | Unset):
            purpose_of_shipment (int | Unset):
            channel_created_at (str | Unset):
            created_at (str | Unset):
            products (list[ListReturnOrdersResponse200DataItemProductsItem] | Unset):
            delivery_code (str | Unset):
            cod (int | Unset):
            shipment_id (int | Unset):
            in_queue (int | Unset):
            shipments (list[ListReturnOrdersResponse200DataItemShipmentsItem] | Unset):
            store_name (str | Unset):
            channel_status (int | Unset):
            customer_alternate_phone (str | Unset):
            pickup_person_name (str | Unset):
            pickup_person_email (str | Unset):
            pickup_person_phone (str | Unset): Masked phone number
            delivery_address (str | Unset):
            return_reason (str | Unset):
            insurance_excluded (bool | Unset):
            refund_method (int | str | Unset):
            suggested_refund_method (None | str | Unset):
            suggested_refund_amount (float | Unset):
            upi_address (str | Unset):
            bank_ifsc (str | Unset):
            account_number (str | Unset):
            account_holder_name (str | Unset):
            bank_name (str | Unset):
            qc_status (str | Unset):
            qc_status_value (int | str | Unset):
            qc_failed_reason (None | str | Unset):
            qc_image (str | Unset):
            qc_count (int | Unset):
            qc_settings (list[ListReturnOrdersResponse200DataItemQcSettingsItem] | Unset):
            mark_as_refunded_date (str | Unset):
            refunded_action (str | Unset):
            refund_status (str | Unset):
            refund_acknowledged_date (str | Unset):
            return_amount_shopify (float | str | Unset):
            refund_error_remarks (str | Unset):
            coupon_code (str | Unset):
            refund_utr (str | Unset):
            tooltip_log (str | Unset):
            previously_cancelled_via (str | Unset):
            previous_cancelation_reason (str | Unset):
            is_insurance_opt (int | None | Unset):
            return_fees (float | Unset):
            refund_amount (float | Unset):
            buyer_comments (str | Unset):
            seller_comments (str | Unset):
            seller_request (ListReturnOrdersResponse200DataItemSellerRequestType0 | None | Unset):
            buyer_images (list[str] | Unset):
            seller_ack_comment (str | Unset):
            return_pickup_address (ReturnPickupAddress | Unset):
            return_delivery_address (ReturnDeliveryAddress | Unset):
            extra_info (ListReturnOrdersResponse200DataItemExtraInfo | Unset):
            pickup_exception_remark (None | str | Unset):
            refund_detail (ListReturnOrdersResponse200DataItemRefundDetail | Unset):
            return_shipping_charges (float | Unset):
     """

    id: int | Unset = UNSET
    channel_id: int | Unset = UNSET
    channel_name: str | Unset = UNSET
    base_channel_code: str | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    customer_name: str | Unset = UNSET
    customer_email: str | Unset = UNSET
    customer_phone: str | Unset = UNSET
    customer_pincode: str | Unset = UNSET
    pickup_code: str | Unset = UNSET
    pickup_location: str | Unset = UNSET
    payment_status: str | Unset = UNSET
    total: float | str | Unset = UNSET
    expedited: int | Unset = UNSET
    sla: str | Unset = UNSET
    shipping_method: str | Unset = UNSET
    status: str | Unset = UNSET
    status_code: int | Unset = UNSET
    payment_method: str | Unset = UNSET
    is_international: int | Unset = UNSET
    purpose_of_shipment: int | Unset = UNSET
    channel_created_at: str | Unset = UNSET
    created_at: str | Unset = UNSET
    products: list[ListReturnOrdersResponse200DataItemProductsItem] | Unset = UNSET
    delivery_code: str | Unset = UNSET
    cod: int | Unset = UNSET
    shipment_id: int | Unset = UNSET
    in_queue: int | Unset = UNSET
    shipments: list[ListReturnOrdersResponse200DataItemShipmentsItem] | Unset = UNSET
    store_name: str | Unset = UNSET
    channel_status: int | Unset = UNSET
    customer_alternate_phone: str | Unset = UNSET
    pickup_person_name: str | Unset = UNSET
    pickup_person_email: str | Unset = UNSET
    pickup_person_phone: str | Unset = UNSET
    delivery_address: str | Unset = UNSET
    return_reason: str | Unset = UNSET
    insurance_excluded: bool | Unset = UNSET
    refund_method: int | str | Unset = UNSET
    suggested_refund_method: None | str | Unset = UNSET
    suggested_refund_amount: float | Unset = UNSET
    upi_address: str | Unset = UNSET
    bank_ifsc: str | Unset = UNSET
    account_number: str | Unset = UNSET
    account_holder_name: str | Unset = UNSET
    bank_name: str | Unset = UNSET
    qc_status: str | Unset = UNSET
    qc_status_value: int | str | Unset = UNSET
    qc_failed_reason: None | str | Unset = UNSET
    qc_image: str | Unset = UNSET
    qc_count: int | Unset = UNSET
    qc_settings: list[ListReturnOrdersResponse200DataItemQcSettingsItem] | Unset = UNSET
    mark_as_refunded_date: str | Unset = UNSET
    refunded_action: str | Unset = UNSET
    refund_status: str | Unset = UNSET
    refund_acknowledged_date: str | Unset = UNSET
    return_amount_shopify: float | str | Unset = UNSET
    refund_error_remarks: str | Unset = UNSET
    coupon_code: str | Unset = UNSET
    refund_utr: str | Unset = UNSET
    tooltip_log: str | Unset = UNSET
    previously_cancelled_via: str | Unset = UNSET
    previous_cancelation_reason: str | Unset = UNSET
    is_insurance_opt: int | None | Unset = UNSET
    return_fees: float | Unset = UNSET
    refund_amount: float | Unset = UNSET
    buyer_comments: str | Unset = UNSET
    seller_comments: str | Unset = UNSET
    seller_request: ListReturnOrdersResponse200DataItemSellerRequestType0 | None | Unset = UNSET
    buyer_images: list[str] | Unset = UNSET
    seller_ack_comment: str | Unset = UNSET
    return_pickup_address: ReturnPickupAddress | Unset = UNSET
    return_delivery_address: ReturnDeliveryAddress | Unset = UNSET
    extra_info: ListReturnOrdersResponse200DataItemExtraInfo | Unset = UNSET
    pickup_exception_remark: None | str | Unset = UNSET
    refund_detail: ListReturnOrdersResponse200DataItemRefundDetail | Unset = UNSET
    return_shipping_charges: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_return_orders_response_200_data_item_extra_info import ListReturnOrdersResponse200DataItemExtraInfo # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_products_item import ListReturnOrdersResponse200DataItemProductsItem # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_qc_settings_item import ListReturnOrdersResponse200DataItemQcSettingsItem # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_refund_detail import ListReturnOrdersResponse200DataItemRefundDetail # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_seller_request_type_0 import ListReturnOrdersResponse200DataItemSellerRequestType0 # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_shipments_item import ListReturnOrdersResponse200DataItemShipmentsItem # noqa: PLC0415
        from ..models.return_delivery_address import ReturnDeliveryAddress # noqa: PLC0415
        from ..models.return_pickup_address import ReturnPickupAddress # noqa: PLC0415
        id = self.id

        channel_id = self.channel_id

        channel_name = self.channel_name

        base_channel_code = self.base_channel_code

        channel_order_id = self.channel_order_id

        customer_name = self.customer_name

        customer_email = self.customer_email

        customer_phone = self.customer_phone

        customer_pincode = self.customer_pincode

        pickup_code = self.pickup_code

        pickup_location = self.pickup_location

        payment_status = self.payment_status

        total: float | str | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        expedited = self.expedited

        sla = self.sla

        shipping_method = self.shipping_method

        status = self.status

        status_code = self.status_code

        payment_method = self.payment_method

        is_international = self.is_international

        purpose_of_shipment = self.purpose_of_shipment

        channel_created_at = self.channel_created_at

        created_at = self.created_at

        products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = []
            for products_item_data in self.products:
                products_item = products_item_data.to_dict()
                products.append(products_item)



        delivery_code = self.delivery_code

        cod = self.cod

        shipment_id = self.shipment_id

        in_queue = self.in_queue

        shipments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.shipments, Unset):
            shipments = []
            for shipments_item_data in self.shipments:
                shipments_item = shipments_item_data.to_dict()
                shipments.append(shipments_item)



        store_name = self.store_name

        channel_status = self.channel_status

        customer_alternate_phone = self.customer_alternate_phone

        pickup_person_name = self.pickup_person_name

        pickup_person_email = self.pickup_person_email

        pickup_person_phone = self.pickup_person_phone

        delivery_address = self.delivery_address

        return_reason = self.return_reason

        insurance_excluded = self.insurance_excluded

        refund_method: int | str | Unset
        if isinstance(self.refund_method, Unset):
            refund_method = UNSET
        else:
            refund_method = self.refund_method

        suggested_refund_method: None | str | Unset
        if isinstance(self.suggested_refund_method, Unset):
            suggested_refund_method = UNSET
        else:
            suggested_refund_method = self.suggested_refund_method

        suggested_refund_amount = self.suggested_refund_amount

        upi_address = self.upi_address

        bank_ifsc = self.bank_ifsc

        account_number = self.account_number

        account_holder_name = self.account_holder_name

        bank_name = self.bank_name

        qc_status = self.qc_status

        qc_status_value: int | str | Unset
        if isinstance(self.qc_status_value, Unset):
            qc_status_value = UNSET
        else:
            qc_status_value = self.qc_status_value

        qc_failed_reason: None | str | Unset
        if isinstance(self.qc_failed_reason, Unset):
            qc_failed_reason = UNSET
        else:
            qc_failed_reason = self.qc_failed_reason

        qc_image = self.qc_image

        qc_count = self.qc_count

        qc_settings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.qc_settings, Unset):
            qc_settings = []
            for qc_settings_item_data in self.qc_settings:
                qc_settings_item = qc_settings_item_data.to_dict()
                qc_settings.append(qc_settings_item)



        mark_as_refunded_date = self.mark_as_refunded_date

        refunded_action = self.refunded_action

        refund_status = self.refund_status

        refund_acknowledged_date = self.refund_acknowledged_date

        return_amount_shopify: float | str | Unset
        if isinstance(self.return_amount_shopify, Unset):
            return_amount_shopify = UNSET
        else:
            return_amount_shopify = self.return_amount_shopify

        refund_error_remarks = self.refund_error_remarks

        coupon_code = self.coupon_code

        refund_utr = self.refund_utr

        tooltip_log = self.tooltip_log

        previously_cancelled_via = self.previously_cancelled_via

        previous_cancelation_reason = self.previous_cancelation_reason

        is_insurance_opt: int | None | Unset
        if isinstance(self.is_insurance_opt, Unset):
            is_insurance_opt = UNSET
        else:
            is_insurance_opt = self.is_insurance_opt

        return_fees = self.return_fees

        refund_amount = self.refund_amount

        buyer_comments = self.buyer_comments

        seller_comments = self.seller_comments

        seller_request: dict[str, Any] | None | Unset
        if isinstance(self.seller_request, Unset):
            seller_request = UNSET
        elif isinstance(self.seller_request, ListReturnOrdersResponse200DataItemSellerRequestType0):
            seller_request = self.seller_request.to_dict()
        else:
            seller_request = self.seller_request

        buyer_images: list[str] | Unset = UNSET
        if not isinstance(self.buyer_images, Unset):
            buyer_images = self.buyer_images



        seller_ack_comment = self.seller_ack_comment

        return_pickup_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_pickup_address, Unset):
            return_pickup_address = self.return_pickup_address.to_dict()

        return_delivery_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_delivery_address, Unset):
            return_delivery_address = self.return_delivery_address.to_dict()

        extra_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extra_info, Unset):
            extra_info = self.extra_info.to_dict()

        pickup_exception_remark: None | str | Unset
        if isinstance(self.pickup_exception_remark, Unset):
            pickup_exception_remark = UNSET
        else:
            pickup_exception_remark = self.pickup_exception_remark

        refund_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.refund_detail, Unset):
            refund_detail = self.refund_detail.to_dict()

        return_shipping_charges = self.return_shipping_charges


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
        if customer_pincode is not UNSET:
            field_dict["customer_pincode"] = customer_pincode
        if pickup_code is not UNSET:
            field_dict["pickup_code"] = pickup_code
        if pickup_location is not UNSET:
            field_dict["pickup_location"] = pickup_location
        if payment_status is not UNSET:
            field_dict["payment_status"] = payment_status
        if total is not UNSET:
            field_dict["total"] = total
        if expedited is not UNSET:
            field_dict["expedited"] = expedited
        if sla is not UNSET:
            field_dict["sla"] = sla
        if shipping_method is not UNSET:
            field_dict["shipping_method"] = shipping_method
        if status is not UNSET:
            field_dict["status"] = status
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if is_international is not UNSET:
            field_dict["is_international"] = is_international
        if purpose_of_shipment is not UNSET:
            field_dict["purpose_of_shipment"] = purpose_of_shipment
        if channel_created_at is not UNSET:
            field_dict["channel_created_at"] = channel_created_at
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if products is not UNSET:
            field_dict["products"] = products
        if delivery_code is not UNSET:
            field_dict["delivery_code"] = delivery_code
        if cod is not UNSET:
            field_dict["cod"] = cod
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if in_queue is not UNSET:
            field_dict["in_queue"] = in_queue
        if shipments is not UNSET:
            field_dict["shipments"] = shipments
        if store_name is not UNSET:
            field_dict["store_name"] = store_name
        if channel_status is not UNSET:
            field_dict["channel_status"] = channel_status
        if customer_alternate_phone is not UNSET:
            field_dict["customer_alternate_phone"] = customer_alternate_phone
        if pickup_person_name is not UNSET:
            field_dict["pickup_person_name"] = pickup_person_name
        if pickup_person_email is not UNSET:
            field_dict["pickup_person_email"] = pickup_person_email
        if pickup_person_phone is not UNSET:
            field_dict["pickup_person_phone"] = pickup_person_phone
        if delivery_address is not UNSET:
            field_dict["delivery_address"] = delivery_address
        if return_reason is not UNSET:
            field_dict["return_reason"] = return_reason
        if insurance_excluded is not UNSET:
            field_dict["insurance_excluded"] = insurance_excluded
        if refund_method is not UNSET:
            field_dict["refund_method"] = refund_method
        if suggested_refund_method is not UNSET:
            field_dict["suggested_refund_method"] = suggested_refund_method
        if suggested_refund_amount is not UNSET:
            field_dict["suggested_refund_amount"] = suggested_refund_amount
        if upi_address is not UNSET:
            field_dict["upi_address"] = upi_address
        if bank_ifsc is not UNSET:
            field_dict["bank_ifsc"] = bank_ifsc
        if account_number is not UNSET:
            field_dict["account_number"] = account_number
        if account_holder_name is not UNSET:
            field_dict["account_holder_name"] = account_holder_name
        if bank_name is not UNSET:
            field_dict["bank_name"] = bank_name
        if qc_status is not UNSET:
            field_dict["qc_status"] = qc_status
        if qc_status_value is not UNSET:
            field_dict["qc_status_value"] = qc_status_value
        if qc_failed_reason is not UNSET:
            field_dict["qc_failed_reason"] = qc_failed_reason
        if qc_image is not UNSET:
            field_dict["qc_image"] = qc_image
        if qc_count is not UNSET:
            field_dict["qc_count"] = qc_count
        if qc_settings is not UNSET:
            field_dict["qc_settings"] = qc_settings
        if mark_as_refunded_date is not UNSET:
            field_dict["mark_as_refunded_date"] = mark_as_refunded_date
        if refunded_action is not UNSET:
            field_dict["refunded_action"] = refunded_action
        if refund_status is not UNSET:
            field_dict["refund_status"] = refund_status
        if refund_acknowledged_date is not UNSET:
            field_dict["refund_acknowledged_date"] = refund_acknowledged_date
        if return_amount_shopify is not UNSET:
            field_dict["return_amount_shopify"] = return_amount_shopify
        if refund_error_remarks is not UNSET:
            field_dict["refund_error_remarks"] = refund_error_remarks
        if coupon_code is not UNSET:
            field_dict["coupon_code"] = coupon_code
        if refund_utr is not UNSET:
            field_dict["refund_utr"] = refund_utr
        if tooltip_log is not UNSET:
            field_dict["tooltip_log"] = tooltip_log
        if previously_cancelled_via is not UNSET:
            field_dict["previously_cancelled_via"] = previously_cancelled_via
        if previous_cancelation_reason is not UNSET:
            field_dict["previous_cancelation_reason"] = previous_cancelation_reason
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if return_fees is not UNSET:
            field_dict["return_fees"] = return_fees
        if refund_amount is not UNSET:
            field_dict["refund_amount"] = refund_amount
        if buyer_comments is not UNSET:
            field_dict["buyer_comments"] = buyer_comments
        if seller_comments is not UNSET:
            field_dict["seller_comments"] = seller_comments
        if seller_request is not UNSET:
            field_dict["seller_request"] = seller_request
        if buyer_images is not UNSET:
            field_dict["buyer_images"] = buyer_images
        if seller_ack_comment is not UNSET:
            field_dict["seller_ack_comment"] = seller_ack_comment
        if return_pickup_address is not UNSET:
            field_dict["return_pickup_address"] = return_pickup_address
        if return_delivery_address is not UNSET:
            field_dict["return_delivery_address"] = return_delivery_address
        if extra_info is not UNSET:
            field_dict["extra_info"] = extra_info
        if pickup_exception_remark is not UNSET:
            field_dict["pickup_exception_remark"] = pickup_exception_remark
        if refund_detail is not UNSET:
            field_dict["refund_detail"] = refund_detail
        if return_shipping_charges is not UNSET:
            field_dict["return_shipping_charges"] = return_shipping_charges

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_return_orders_response_200_data_item_extra_info import ListReturnOrdersResponse200DataItemExtraInfo # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_products_item import ListReturnOrdersResponse200DataItemProductsItem # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_qc_settings_item import ListReturnOrdersResponse200DataItemQcSettingsItem # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_refund_detail import ListReturnOrdersResponse200DataItemRefundDetail # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_seller_request_type_0 import ListReturnOrdersResponse200DataItemSellerRequestType0 # noqa: PLC0415
        from ..models.list_return_orders_response_200_data_item_shipments_item import ListReturnOrdersResponse200DataItemShipmentsItem # noqa: PLC0415
        from ..models.return_delivery_address import ReturnDeliveryAddress # noqa: PLC0415
        from ..models.return_pickup_address import ReturnPickupAddress # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        channel_name = d.pop("channel_name", UNSET)

        base_channel_code = d.pop("base_channel_code", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        customer_name = d.pop("customer_name", UNSET)

        customer_email = d.pop("customer_email", UNSET)

        customer_phone = d.pop("customer_phone", UNSET)

        customer_pincode = d.pop("customer_pincode", UNSET)

        pickup_code = d.pop("pickup_code", UNSET)

        pickup_location = d.pop("pickup_location", UNSET)

        payment_status = d.pop("payment_status", UNSET)

        def _parse_total(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        total = _parse_total(d.pop("total", UNSET))


        expedited = d.pop("expedited", UNSET)

        sla = d.pop("sla", UNSET)

        shipping_method = d.pop("shipping_method", UNSET)

        status = d.pop("status", UNSET)

        status_code = d.pop("status_code", UNSET)

        payment_method = d.pop("payment_method", UNSET)

        is_international = d.pop("is_international", UNSET)

        purpose_of_shipment = d.pop("purpose_of_shipment", UNSET)

        channel_created_at = d.pop("channel_created_at", UNSET)

        created_at = d.pop("created_at", UNSET)

        _products = d.pop("products", UNSET)
        products: list[ListReturnOrdersResponse200DataItemProductsItem] | Unset = UNSET
        if _products is not UNSET:
            products = []
            for products_item_data in _products:
                products_item = ListReturnOrdersResponse200DataItemProductsItem.from_dict(products_item_data)



                products.append(products_item)


        delivery_code = d.pop("delivery_code", UNSET)

        cod = d.pop("cod", UNSET)

        shipment_id = d.pop("shipment_id", UNSET)

        in_queue = d.pop("in_queue", UNSET)

        _shipments = d.pop("shipments", UNSET)
        shipments: list[ListReturnOrdersResponse200DataItemShipmentsItem] | Unset = UNSET
        if _shipments is not UNSET:
            shipments = []
            for shipments_item_data in _shipments:
                shipments_item = ListReturnOrdersResponse200DataItemShipmentsItem.from_dict(shipments_item_data)



                shipments.append(shipments_item)


        store_name = d.pop("store_name", UNSET)

        channel_status = d.pop("channel_status", UNSET)

        customer_alternate_phone = d.pop("customer_alternate_phone", UNSET)

        pickup_person_name = d.pop("pickup_person_name", UNSET)

        pickup_person_email = d.pop("pickup_person_email", UNSET)

        pickup_person_phone = d.pop("pickup_person_phone", UNSET)

        delivery_address = d.pop("delivery_address", UNSET)

        return_reason = d.pop("return_reason", UNSET)

        insurance_excluded = d.pop("insurance_excluded", UNSET)

        def _parse_refund_method(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        refund_method = _parse_refund_method(d.pop("refund_method", UNSET))


        def _parse_suggested_refund_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suggested_refund_method = _parse_suggested_refund_method(d.pop("suggested_refund_method", UNSET))


        suggested_refund_amount = d.pop("suggested_refund_amount", UNSET)

        upi_address = d.pop("upi_address", UNSET)

        bank_ifsc = d.pop("bank_ifsc", UNSET)

        account_number = d.pop("account_number", UNSET)

        account_holder_name = d.pop("account_holder_name", UNSET)

        bank_name = d.pop("bank_name", UNSET)

        qc_status = d.pop("qc_status", UNSET)

        def _parse_qc_status_value(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        qc_status_value = _parse_qc_status_value(d.pop("qc_status_value", UNSET))


        def _parse_qc_failed_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        qc_failed_reason = _parse_qc_failed_reason(d.pop("qc_failed_reason", UNSET))


        qc_image = d.pop("qc_image", UNSET)

        qc_count = d.pop("qc_count", UNSET)

        _qc_settings = d.pop("qc_settings", UNSET)
        qc_settings: list[ListReturnOrdersResponse200DataItemQcSettingsItem] | Unset = UNSET
        if _qc_settings is not UNSET:
            qc_settings = []
            for qc_settings_item_data in _qc_settings:
                qc_settings_item = ListReturnOrdersResponse200DataItemQcSettingsItem.from_dict(qc_settings_item_data)



                qc_settings.append(qc_settings_item)


        mark_as_refunded_date = d.pop("mark_as_refunded_date", UNSET)

        refunded_action = d.pop("refunded_action", UNSET)

        refund_status = d.pop("refund_status", UNSET)

        refund_acknowledged_date = d.pop("refund_acknowledged_date", UNSET)

        def _parse_return_amount_shopify(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        return_amount_shopify = _parse_return_amount_shopify(d.pop("return_amount_shopify", UNSET))


        refund_error_remarks = d.pop("refund_error_remarks", UNSET)

        coupon_code = d.pop("coupon_code", UNSET)

        refund_utr = d.pop("refund_utr", UNSET)

        tooltip_log = d.pop("tooltip_log", UNSET)

        previously_cancelled_via = d.pop("previously_cancelled_via", UNSET)

        previous_cancelation_reason = d.pop("previous_cancelation_reason", UNSET)

        def _parse_is_insurance_opt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        is_insurance_opt = _parse_is_insurance_opt(d.pop("is_insurance_opt", UNSET))


        return_fees = d.pop("return_fees", UNSET)

        refund_amount = d.pop("refund_amount", UNSET)

        buyer_comments = d.pop("buyer_comments", UNSET)

        seller_comments = d.pop("seller_comments", UNSET)

        def _parse_seller_request(data: object) -> ListReturnOrdersResponse200DataItemSellerRequestType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seller_request_type_0 = ListReturnOrdersResponse200DataItemSellerRequestType0.from_dict(data)



                return seller_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListReturnOrdersResponse200DataItemSellerRequestType0 | None | Unset, data)

        seller_request = _parse_seller_request(d.pop("seller_request", UNSET))


        buyer_images = cast(list[str], d.pop("buyer_images", UNSET))


        seller_ack_comment = d.pop("seller_ack_comment", UNSET)

        _return_pickup_address = d.pop("return_pickup_address", UNSET)
        return_pickup_address: ReturnPickupAddress | Unset
        if isinstance(_return_pickup_address,  Unset):
            return_pickup_address = UNSET
        else:
            return_pickup_address = ReturnPickupAddress.from_dict(_return_pickup_address)




        _return_delivery_address = d.pop("return_delivery_address", UNSET)
        return_delivery_address: ReturnDeliveryAddress | Unset
        if isinstance(_return_delivery_address,  Unset):
            return_delivery_address = UNSET
        else:
            return_delivery_address = ReturnDeliveryAddress.from_dict(_return_delivery_address)




        _extra_info = d.pop("extra_info", UNSET)
        extra_info: ListReturnOrdersResponse200DataItemExtraInfo | Unset
        if isinstance(_extra_info,  Unset):
            extra_info = UNSET
        else:
            extra_info = ListReturnOrdersResponse200DataItemExtraInfo.from_dict(_extra_info)




        def _parse_pickup_exception_remark(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pickup_exception_remark = _parse_pickup_exception_remark(d.pop("pickup_exception_remark", UNSET))


        _refund_detail = d.pop("refund_detail", UNSET)
        refund_detail: ListReturnOrdersResponse200DataItemRefundDetail | Unset
        if isinstance(_refund_detail,  Unset):
            refund_detail = UNSET
        else:
            refund_detail = ListReturnOrdersResponse200DataItemRefundDetail.from_dict(_refund_detail)




        return_shipping_charges = d.pop("return_shipping_charges", UNSET)

        list_return_orders_response_200_data_item = cls(
            id=id,
            channel_id=channel_id,
            channel_name=channel_name,
            base_channel_code=base_channel_code,
            channel_order_id=channel_order_id,
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            customer_pincode=customer_pincode,
            pickup_code=pickup_code,
            pickup_location=pickup_location,
            payment_status=payment_status,
            total=total,
            expedited=expedited,
            sla=sla,
            shipping_method=shipping_method,
            status=status,
            status_code=status_code,
            payment_method=payment_method,
            is_international=is_international,
            purpose_of_shipment=purpose_of_shipment,
            channel_created_at=channel_created_at,
            created_at=created_at,
            products=products,
            delivery_code=delivery_code,
            cod=cod,
            shipment_id=shipment_id,
            in_queue=in_queue,
            shipments=shipments,
            store_name=store_name,
            channel_status=channel_status,
            customer_alternate_phone=customer_alternate_phone,
            pickup_person_name=pickup_person_name,
            pickup_person_email=pickup_person_email,
            pickup_person_phone=pickup_person_phone,
            delivery_address=delivery_address,
            return_reason=return_reason,
            insurance_excluded=insurance_excluded,
            refund_method=refund_method,
            suggested_refund_method=suggested_refund_method,
            suggested_refund_amount=suggested_refund_amount,
            upi_address=upi_address,
            bank_ifsc=bank_ifsc,
            account_number=account_number,
            account_holder_name=account_holder_name,
            bank_name=bank_name,
            qc_status=qc_status,
            qc_status_value=qc_status_value,
            qc_failed_reason=qc_failed_reason,
            qc_image=qc_image,
            qc_count=qc_count,
            qc_settings=qc_settings,
            mark_as_refunded_date=mark_as_refunded_date,
            refunded_action=refunded_action,
            refund_status=refund_status,
            refund_acknowledged_date=refund_acknowledged_date,
            return_amount_shopify=return_amount_shopify,
            refund_error_remarks=refund_error_remarks,
            coupon_code=coupon_code,
            refund_utr=refund_utr,
            tooltip_log=tooltip_log,
            previously_cancelled_via=previously_cancelled_via,
            previous_cancelation_reason=previous_cancelation_reason,
            is_insurance_opt=is_insurance_opt,
            return_fees=return_fees,
            refund_amount=refund_amount,
            buyer_comments=buyer_comments,
            seller_comments=seller_comments,
            seller_request=seller_request,
            buyer_images=buyer_images,
            seller_ack_comment=seller_ack_comment,
            return_pickup_address=return_pickup_address,
            return_delivery_address=return_delivery_address,
            extra_info=extra_info,
            pickup_exception_remark=pickup_exception_remark,
            refund_detail=refund_detail,
            return_shipping_charges=return_shipping_charges,
        )


        list_return_orders_response_200_data_item.additional_properties = d
        return list_return_orders_response_200_data_item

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
