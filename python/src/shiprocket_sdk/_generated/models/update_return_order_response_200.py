from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_return_order_response_200_hsn_details import UpdateReturnOrderResponse200HsnDetails
  from ..models.update_return_order_response_200_inter_details import UpdateReturnOrderResponse200InterDetails
  from ..models.update_return_order_response_200_intern_details import UpdateReturnOrderResponse200InternDetails
  from ..models.update_return_order_response_200_order_confirm import UpdateReturnOrderResponse200OrderConfirm
  from ..models.update_return_order_response_200_payment_method import UpdateReturnOrderResponse200PaymentMethod
  from ..models.update_return_order_response_200_pickup_address import UpdateReturnOrderResponse200PickupAddress
  from ..models.update_return_order_response_200_product_details import UpdateReturnOrderResponse200ProductDetails
  from ..models.update_return_order_response_200_product_imei import UpdateReturnOrderResponse200ProductImei
  from ..models.update_return_order_response_200_qc_details import UpdateReturnOrderResponse200QcDetails
  from ..models.update_return_order_response_200_refund_mode import UpdateReturnOrderResponse200RefundMode
  from ..models.update_return_order_response_200_return_reason import UpdateReturnOrderResponse200ReturnReason
  from ..models.update_return_order_response_200_return_warehouse_address import UpdateReturnOrderResponse200ReturnWarehouseAddress
  from ..models.update_return_order_response_200_shipping_address import UpdateReturnOrderResponse200ShippingAddress





T = TypeVar("T", bound="UpdateReturnOrderResponse200")



@_attrs_define
class UpdateReturnOrderResponse200:
    """ 
        Attributes:
            success (bool | Unset): Present only on early-exit failures (order not found, courier not found / update failed,
                LUT number missing).
            message (str | Unset): Failure reason on early-exit failures.
            payment_method (UpdateReturnOrderResponse200PaymentMethod | Unset):
            pickup_address (UpdateReturnOrderResponse200PickupAddress | Unset):
            shipping_address (UpdateReturnOrderResponse200ShippingAddress | Unset):
            product_details (UpdateReturnOrderResponse200ProductDetails | Unset):
            product_imei (UpdateReturnOrderResponse200ProductImei | Unset):
            hsn_details (UpdateReturnOrderResponse200HsnDetails | Unset):
            inter_details (UpdateReturnOrderResponse200InterDetails | Unset):
            intern_details (UpdateReturnOrderResponse200InternDetails | Unset):
            qc_details (UpdateReturnOrderResponse200QcDetails | Unset):
            refund_mode (UpdateReturnOrderResponse200RefundMode | Unset):
            return_reason (UpdateReturnOrderResponse200ReturnReason | Unset):
            return_warehouse_address (UpdateReturnOrderResponse200ReturnWarehouseAddress | Unset):
            order_confirm (UpdateReturnOrderResponse200OrderConfirm | Unset):
     """

    success: bool | Unset = UNSET
    message: str | Unset = UNSET
    payment_method: UpdateReturnOrderResponse200PaymentMethod | Unset = UNSET
    pickup_address: UpdateReturnOrderResponse200PickupAddress | Unset = UNSET
    shipping_address: UpdateReturnOrderResponse200ShippingAddress | Unset = UNSET
    product_details: UpdateReturnOrderResponse200ProductDetails | Unset = UNSET
    product_imei: UpdateReturnOrderResponse200ProductImei | Unset = UNSET
    hsn_details: UpdateReturnOrderResponse200HsnDetails | Unset = UNSET
    inter_details: UpdateReturnOrderResponse200InterDetails | Unset = UNSET
    intern_details: UpdateReturnOrderResponse200InternDetails | Unset = UNSET
    qc_details: UpdateReturnOrderResponse200QcDetails | Unset = UNSET
    refund_mode: UpdateReturnOrderResponse200RefundMode | Unset = UNSET
    return_reason: UpdateReturnOrderResponse200ReturnReason | Unset = UNSET
    return_warehouse_address: UpdateReturnOrderResponse200ReturnWarehouseAddress | Unset = UNSET
    order_confirm: UpdateReturnOrderResponse200OrderConfirm | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_return_order_response_200_hsn_details import UpdateReturnOrderResponse200HsnDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_inter_details import UpdateReturnOrderResponse200InterDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_intern_details import UpdateReturnOrderResponse200InternDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_order_confirm import UpdateReturnOrderResponse200OrderConfirm # noqa: PLC0415
        from ..models.update_return_order_response_200_payment_method import UpdateReturnOrderResponse200PaymentMethod # noqa: PLC0415
        from ..models.update_return_order_response_200_pickup_address import UpdateReturnOrderResponse200PickupAddress # noqa: PLC0415
        from ..models.update_return_order_response_200_product_details import UpdateReturnOrderResponse200ProductDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_product_imei import UpdateReturnOrderResponse200ProductImei # noqa: PLC0415
        from ..models.update_return_order_response_200_qc_details import UpdateReturnOrderResponse200QcDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_refund_mode import UpdateReturnOrderResponse200RefundMode # noqa: PLC0415
        from ..models.update_return_order_response_200_return_reason import UpdateReturnOrderResponse200ReturnReason # noqa: PLC0415
        from ..models.update_return_order_response_200_return_warehouse_address import UpdateReturnOrderResponse200ReturnWarehouseAddress # noqa: PLC0415
        from ..models.update_return_order_response_200_shipping_address import UpdateReturnOrderResponse200ShippingAddress # noqa: PLC0415
        success = self.success

        message = self.message

        payment_method: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_method, Unset):
            payment_method = self.payment_method.to_dict()

        pickup_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pickup_address, Unset):
            pickup_address = self.pickup_address.to_dict()

        shipping_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipping_address, Unset):
            shipping_address = self.shipping_address.to_dict()

        product_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_details, Unset):
            product_details = self.product_details.to_dict()

        product_imei: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_imei, Unset):
            product_imei = self.product_imei.to_dict()

        hsn_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hsn_details, Unset):
            hsn_details = self.hsn_details.to_dict()

        inter_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inter_details, Unset):
            inter_details = self.inter_details.to_dict()

        intern_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.intern_details, Unset):
            intern_details = self.intern_details.to_dict()

        qc_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_details, Unset):
            qc_details = self.qc_details.to_dict()

        refund_mode: dict[str, Any] | Unset = UNSET
        if not isinstance(self.refund_mode, Unset):
            refund_mode = self.refund_mode.to_dict()

        return_reason: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_reason, Unset):
            return_reason = self.return_reason.to_dict()

        return_warehouse_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_warehouse_address, Unset):
            return_warehouse_address = self.return_warehouse_address.to_dict()

        order_confirm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order_confirm, Unset):
            order_confirm = self.order_confirm.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if success is not UNSET:
            field_dict["success"] = success
        if message is not UNSET:
            field_dict["message"] = message
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if pickup_address is not UNSET:
            field_dict["pickup_address"] = pickup_address
        if shipping_address is not UNSET:
            field_dict["shipping_address"] = shipping_address
        if product_details is not UNSET:
            field_dict["product_details"] = product_details
        if product_imei is not UNSET:
            field_dict["product_imei"] = product_imei
        if hsn_details is not UNSET:
            field_dict["hsn_details"] = hsn_details
        if inter_details is not UNSET:
            field_dict["inter_details"] = inter_details
        if intern_details is not UNSET:
            field_dict["intern_details"] = intern_details
        if qc_details is not UNSET:
            field_dict["qc_details"] = qc_details
        if refund_mode is not UNSET:
            field_dict["refund_mode"] = refund_mode
        if return_reason is not UNSET:
            field_dict["return_reason"] = return_reason
        if return_warehouse_address is not UNSET:
            field_dict["return_warehouse_address"] = return_warehouse_address
        if order_confirm is not UNSET:
            field_dict["order_confirm"] = order_confirm

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_return_order_response_200_hsn_details import UpdateReturnOrderResponse200HsnDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_inter_details import UpdateReturnOrderResponse200InterDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_intern_details import UpdateReturnOrderResponse200InternDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_order_confirm import UpdateReturnOrderResponse200OrderConfirm # noqa: PLC0415
        from ..models.update_return_order_response_200_payment_method import UpdateReturnOrderResponse200PaymentMethod # noqa: PLC0415
        from ..models.update_return_order_response_200_pickup_address import UpdateReturnOrderResponse200PickupAddress # noqa: PLC0415
        from ..models.update_return_order_response_200_product_details import UpdateReturnOrderResponse200ProductDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_product_imei import UpdateReturnOrderResponse200ProductImei # noqa: PLC0415
        from ..models.update_return_order_response_200_qc_details import UpdateReturnOrderResponse200QcDetails # noqa: PLC0415
        from ..models.update_return_order_response_200_refund_mode import UpdateReturnOrderResponse200RefundMode # noqa: PLC0415
        from ..models.update_return_order_response_200_return_reason import UpdateReturnOrderResponse200ReturnReason # noqa: PLC0415
        from ..models.update_return_order_response_200_return_warehouse_address import UpdateReturnOrderResponse200ReturnWarehouseAddress # noqa: PLC0415
        from ..models.update_return_order_response_200_shipping_address import UpdateReturnOrderResponse200ShippingAddress # noqa: PLC0415
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        message = d.pop("message", UNSET)

        _payment_method = d.pop("payment_method", UNSET)
        payment_method: UpdateReturnOrderResponse200PaymentMethod | Unset
        if isinstance(_payment_method,  Unset):
            payment_method = UNSET
        else:
            payment_method = UpdateReturnOrderResponse200PaymentMethod.from_dict(_payment_method)




        _pickup_address = d.pop("pickup_address", UNSET)
        pickup_address: UpdateReturnOrderResponse200PickupAddress | Unset
        if isinstance(_pickup_address,  Unset):
            pickup_address = UNSET
        else:
            pickup_address = UpdateReturnOrderResponse200PickupAddress.from_dict(_pickup_address)




        _shipping_address = d.pop("shipping_address", UNSET)
        shipping_address: UpdateReturnOrderResponse200ShippingAddress | Unset
        if isinstance(_shipping_address,  Unset):
            shipping_address = UNSET
        else:
            shipping_address = UpdateReturnOrderResponse200ShippingAddress.from_dict(_shipping_address)




        _product_details = d.pop("product_details", UNSET)
        product_details: UpdateReturnOrderResponse200ProductDetails | Unset
        if isinstance(_product_details,  Unset):
            product_details = UNSET
        else:
            product_details = UpdateReturnOrderResponse200ProductDetails.from_dict(_product_details)




        _product_imei = d.pop("product_imei", UNSET)
        product_imei: UpdateReturnOrderResponse200ProductImei | Unset
        if isinstance(_product_imei,  Unset):
            product_imei = UNSET
        else:
            product_imei = UpdateReturnOrderResponse200ProductImei.from_dict(_product_imei)




        _hsn_details = d.pop("hsn_details", UNSET)
        hsn_details: UpdateReturnOrderResponse200HsnDetails | Unset
        if isinstance(_hsn_details,  Unset):
            hsn_details = UNSET
        else:
            hsn_details = UpdateReturnOrderResponse200HsnDetails.from_dict(_hsn_details)




        _inter_details = d.pop("inter_details", UNSET)
        inter_details: UpdateReturnOrderResponse200InterDetails | Unset
        if isinstance(_inter_details,  Unset):
            inter_details = UNSET
        else:
            inter_details = UpdateReturnOrderResponse200InterDetails.from_dict(_inter_details)




        _intern_details = d.pop("intern_details", UNSET)
        intern_details: UpdateReturnOrderResponse200InternDetails | Unset
        if isinstance(_intern_details,  Unset):
            intern_details = UNSET
        else:
            intern_details = UpdateReturnOrderResponse200InternDetails.from_dict(_intern_details)




        _qc_details = d.pop("qc_details", UNSET)
        qc_details: UpdateReturnOrderResponse200QcDetails | Unset
        if isinstance(_qc_details,  Unset):
            qc_details = UNSET
        else:
            qc_details = UpdateReturnOrderResponse200QcDetails.from_dict(_qc_details)




        _refund_mode = d.pop("refund_mode", UNSET)
        refund_mode: UpdateReturnOrderResponse200RefundMode | Unset
        if isinstance(_refund_mode,  Unset):
            refund_mode = UNSET
        else:
            refund_mode = UpdateReturnOrderResponse200RefundMode.from_dict(_refund_mode)




        _return_reason = d.pop("return_reason", UNSET)
        return_reason: UpdateReturnOrderResponse200ReturnReason | Unset
        if isinstance(_return_reason,  Unset):
            return_reason = UNSET
        else:
            return_reason = UpdateReturnOrderResponse200ReturnReason.from_dict(_return_reason)




        _return_warehouse_address = d.pop("return_warehouse_address", UNSET)
        return_warehouse_address: UpdateReturnOrderResponse200ReturnWarehouseAddress | Unset
        if isinstance(_return_warehouse_address,  Unset):
            return_warehouse_address = UNSET
        else:
            return_warehouse_address = UpdateReturnOrderResponse200ReturnWarehouseAddress.from_dict(_return_warehouse_address)




        _order_confirm = d.pop("order_confirm", UNSET)
        order_confirm: UpdateReturnOrderResponse200OrderConfirm | Unset
        if isinstance(_order_confirm,  Unset):
            order_confirm = UNSET
        else:
            order_confirm = UpdateReturnOrderResponse200OrderConfirm.from_dict(_order_confirm)




        update_return_order_response_200 = cls(
            success=success,
            message=message,
            payment_method=payment_method,
            pickup_address=pickup_address,
            shipping_address=shipping_address,
            product_details=product_details,
            product_imei=product_imei,
            hsn_details=hsn_details,
            inter_details=inter_details,
            intern_details=intern_details,
            qc_details=qc_details,
            refund_mode=refund_mode,
            return_reason=return_reason,
            return_warehouse_address=return_warehouse_address,
            order_confirm=order_confirm,
        )


        update_return_order_response_200.additional_properties = d
        return update_return_order_response_200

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
