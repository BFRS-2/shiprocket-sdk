from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListBillingDiscrepanciesResponse200DataItem")



@_attrs_define
class ListBillingDiscrepanciesResponse200DataItem:
    """ 
        Attributes:
            id (int | Unset): Id of the AWB record for the shipment.
            assigned_date_time (str | Unset): When the AWB was assigned.
            order_id (int | Unset): Shiprocket order id.
            channel_order_id (str | Unset): Your channel order id.
            awb_code (str | Unset): AWB number.
            courier_name (str | Unset): Courier name.
            applied_weight (float | Unset): Weight applied at AWB assignment (kg).
            charged_weight (float | Unset): Weight charged after the discrepancy (kg).
            total_applied_amount (float | Unset): Forward plus RTO amount charged on the applied weight.
            fwd_applied_amount (float | Unset): Forward amount charged on the applied weight.
            rto_applied_amount (float | Unset): RTO amount charged on the applied weight.
            total_charged_amount (float | Unset): Total amount charged on the discrepancy (forward plus RTO).
            fwd_charged_amount (float | Unset): Forward amount charged on the charged weight.
            product_details_sku (str | Unset): Channel SKU of the product.
            product_details_name (str | Unset): Product name.
            rto_charged_amount (float | Unset): RTO amount charged on the charged weight.
            weight_discrepancy_date (str | Unset): When the discrepancy was raised.
            wd_count (int | Unset): Number of weight discrepancies for the AWB; always 1 (each row is one discrepancy).
     """

    id: int | Unset = UNSET
    assigned_date_time: str | Unset = UNSET
    order_id: int | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    awb_code: str | Unset = UNSET
    courier_name: str | Unset = UNSET
    applied_weight: float | Unset = UNSET
    charged_weight: float | Unset = UNSET
    total_applied_amount: float | Unset = UNSET
    fwd_applied_amount: float | Unset = UNSET
    rto_applied_amount: float | Unset = UNSET
    total_charged_amount: float | Unset = UNSET
    fwd_charged_amount: float | Unset = UNSET
    product_details_sku: str | Unset = UNSET
    product_details_name: str | Unset = UNSET
    rto_charged_amount: float | Unset = UNSET
    weight_discrepancy_date: str | Unset = UNSET
    wd_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        assigned_date_time = self.assigned_date_time

        order_id = self.order_id

        channel_order_id = self.channel_order_id

        awb_code = self.awb_code

        courier_name = self.courier_name

        applied_weight = self.applied_weight

        charged_weight = self.charged_weight

        total_applied_amount = self.total_applied_amount

        fwd_applied_amount = self.fwd_applied_amount

        rto_applied_amount = self.rto_applied_amount

        total_charged_amount = self.total_charged_amount

        fwd_charged_amount = self.fwd_charged_amount

        product_details_sku = self.product_details_sku

        product_details_name = self.product_details_name

        rto_charged_amount = self.rto_charged_amount

        weight_discrepancy_date = self.weight_discrepancy_date

        wd_count = self.wd_count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if assigned_date_time is not UNSET:
            field_dict["assigned_date_time"] = assigned_date_time
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if applied_weight is not UNSET:
            field_dict["applied_weight"] = applied_weight
        if charged_weight is not UNSET:
            field_dict["charged_weight"] = charged_weight
        if total_applied_amount is not UNSET:
            field_dict["total_applied_amount"] = total_applied_amount
        if fwd_applied_amount is not UNSET:
            field_dict["fwd_applied_amount"] = fwd_applied_amount
        if rto_applied_amount is not UNSET:
            field_dict["rto_applied_amount"] = rto_applied_amount
        if total_charged_amount is not UNSET:
            field_dict["total_charged_amount"] = total_charged_amount
        if fwd_charged_amount is not UNSET:
            field_dict["fwd_charged_amount"] = fwd_charged_amount
        if product_details_sku is not UNSET:
            field_dict["product_details_sku"] = product_details_sku
        if product_details_name is not UNSET:
            field_dict["product_details_name"] = product_details_name
        if rto_charged_amount is not UNSET:
            field_dict["rto_charged_amount"] = rto_charged_amount
        if weight_discrepancy_date is not UNSET:
            field_dict["weight_discrepancy_date"] = weight_discrepancy_date
        if wd_count is not UNSET:
            field_dict["wd_count"] = wd_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        assigned_date_time = d.pop("assigned_date_time", UNSET)

        order_id = d.pop("order_id", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        applied_weight = d.pop("applied_weight", UNSET)

        charged_weight = d.pop("charged_weight", UNSET)

        total_applied_amount = d.pop("total_applied_amount", UNSET)

        fwd_applied_amount = d.pop("fwd_applied_amount", UNSET)

        rto_applied_amount = d.pop("rto_applied_amount", UNSET)

        total_charged_amount = d.pop("total_charged_amount", UNSET)

        fwd_charged_amount = d.pop("fwd_charged_amount", UNSET)

        product_details_sku = d.pop("product_details_sku", UNSET)

        product_details_name = d.pop("product_details_name", UNSET)

        rto_charged_amount = d.pop("rto_charged_amount", UNSET)

        weight_discrepancy_date = d.pop("weight_discrepancy_date", UNSET)

        wd_count = d.pop("wd_count", UNSET)

        list_billing_discrepancies_response_200_data_item = cls(
            id=id,
            assigned_date_time=assigned_date_time,
            order_id=order_id,
            channel_order_id=channel_order_id,
            awb_code=awb_code,
            courier_name=courier_name,
            applied_weight=applied_weight,
            charged_weight=charged_weight,
            total_applied_amount=total_applied_amount,
            fwd_applied_amount=fwd_applied_amount,
            rto_applied_amount=rto_applied_amount,
            total_charged_amount=total_charged_amount,
            fwd_charged_amount=fwd_charged_amount,
            product_details_sku=product_details_sku,
            product_details_name=product_details_name,
            rto_charged_amount=rto_charged_amount,
            weight_discrepancy_date=weight_discrepancy_date,
            wd_count=wd_count,
        )


        list_billing_discrepancies_response_200_data_item.additional_properties = d
        return list_billing_discrepancies_response_200_data_item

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
