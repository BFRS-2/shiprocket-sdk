from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OrderShipment")



@_attrs_define
class OrderShipment:
    """ Primary shipment for the order.

        Attributes:
            id (int | Unset):
            order_id (int | Unset):
            order_product_id (int | None | Unset):
            channel_id (int | Unset):
            code (str | Unset):
            cost (str | Unset):
            tax (str | Unset):
            awb (None | str | Unset):
            rto_awb (str | Unset):
            awb_assign_date (None | Unset):
            etd (str | Unset):
            delivered_date (str | Unset):
            quantity (int | Unset):
            cod_charges (str | Unset):
            number (None | str | Unset):
            name (None | str | Unset):
            order_item_id (None | str | Unset):
            weight (str | Unset):
            volumetric_weight (float | Unset):
            dimensions (str | Unset):
            comment (str | Unset):
            courier (str | Unset):
            courier_id (str | Unset):
            manifest_id (str | Unset):
            manifest_escalate (bool | Unset):
            status (str | Unset):
            isd_code (str | Unset):
            created_at (str | Unset):
            updated_at (str | Unset):
            pod (None | Unset):
            eway_bill_number (str | Unset):
            eway_bill_date (None | Unset):
            length (int | Unset):
            breadth (int | Unset):
            height (int | Unset):
            rto_initiated_date (str | Unset):
            rto_delivered_date (str | Unset):
            shipped_date (str | Unset):
            package_images (str | Unset):
            is_rto (bool | Unset):
            eway_required (bool | Unset):
            invoice_link (str | Unset):
            is_darkstore_courier (int | Unset):
            courier_custom_rule (str | Unset):
            is_single_shipment (bool | Unset):
     """

    id: int | Unset = UNSET
    order_id: int | Unset = UNSET
    order_product_id: int | None | Unset = UNSET
    channel_id: int | Unset = UNSET
    code: str | Unset = UNSET
    cost: str | Unset = UNSET
    tax: str | Unset = UNSET
    awb: None | str | Unset = UNSET
    rto_awb: str | Unset = UNSET
    awb_assign_date: None | Unset = UNSET
    etd: str | Unset = UNSET
    delivered_date: str | Unset = UNSET
    quantity: int | Unset = UNSET
    cod_charges: str | Unset = UNSET
    number: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    order_item_id: None | str | Unset = UNSET
    weight: str | Unset = UNSET
    volumetric_weight: float | Unset = UNSET
    dimensions: str | Unset = UNSET
    comment: str | Unset = UNSET
    courier: str | Unset = UNSET
    courier_id: str | Unset = UNSET
    manifest_id: str | Unset = UNSET
    manifest_escalate: bool | Unset = UNSET
    status: str | Unset = UNSET
    isd_code: str | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    pod: None | Unset = UNSET
    eway_bill_number: str | Unset = UNSET
    eway_bill_date: None | Unset = UNSET
    length: int | Unset = UNSET
    breadth: int | Unset = UNSET
    height: int | Unset = UNSET
    rto_initiated_date: str | Unset = UNSET
    rto_delivered_date: str | Unset = UNSET
    shipped_date: str | Unset = UNSET
    package_images: str | Unset = UNSET
    is_rto: bool | Unset = UNSET
    eway_required: bool | Unset = UNSET
    invoice_link: str | Unset = UNSET
    is_darkstore_courier: int | Unset = UNSET
    courier_custom_rule: str | Unset = UNSET
    is_single_shipment: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        order_id = self.order_id

        order_product_id: int | None | Unset
        if isinstance(self.order_product_id, Unset):
            order_product_id = UNSET
        else:
            order_product_id = self.order_product_id

        channel_id = self.channel_id

        code = self.code

        cost = self.cost

        tax = self.tax

        awb: None | str | Unset
        if isinstance(self.awb, Unset):
            awb = UNSET
        else:
            awb = self.awb

        rto_awb = self.rto_awb

        awb_assign_date = self.awb_assign_date

        etd = self.etd

        delivered_date = self.delivered_date

        quantity = self.quantity

        cod_charges = self.cod_charges

        number: None | str | Unset
        if isinstance(self.number, Unset):
            number = UNSET
        else:
            number = self.number

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        order_item_id: None | str | Unset
        if isinstance(self.order_item_id, Unset):
            order_item_id = UNSET
        else:
            order_item_id = self.order_item_id

        weight = self.weight

        volumetric_weight = self.volumetric_weight

        dimensions = self.dimensions

        comment = self.comment

        courier = self.courier

        courier_id = self.courier_id

        manifest_id = self.manifest_id

        manifest_escalate = self.manifest_escalate

        status = self.status

        isd_code = self.isd_code

        created_at = self.created_at

        updated_at = self.updated_at

        pod = self.pod

        eway_bill_number = self.eway_bill_number

        eway_bill_date = self.eway_bill_date

        length = self.length

        breadth = self.breadth

        height = self.height

        rto_initiated_date = self.rto_initiated_date

        rto_delivered_date = self.rto_delivered_date

        shipped_date = self.shipped_date

        package_images = self.package_images

        is_rto = self.is_rto

        eway_required = self.eway_required

        invoice_link = self.invoice_link

        is_darkstore_courier = self.is_darkstore_courier

        courier_custom_rule = self.courier_custom_rule

        is_single_shipment = self.is_single_shipment


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if order_product_id is not UNSET:
            field_dict["order_product_id"] = order_product_id
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if code is not UNSET:
            field_dict["code"] = code
        if cost is not UNSET:
            field_dict["cost"] = cost
        if tax is not UNSET:
            field_dict["tax"] = tax
        if awb is not UNSET:
            field_dict["awb"] = awb
        if rto_awb is not UNSET:
            field_dict["rto_awb"] = rto_awb
        if awb_assign_date is not UNSET:
            field_dict["awb_assign_date"] = awb_assign_date
        if etd is not UNSET:
            field_dict["etd"] = etd
        if delivered_date is not UNSET:
            field_dict["delivered_date"] = delivered_date
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if cod_charges is not UNSET:
            field_dict["cod_charges"] = cod_charges
        if number is not UNSET:
            field_dict["number"] = number
        if name is not UNSET:
            field_dict["name"] = name
        if order_item_id is not UNSET:
            field_dict["order_item_id"] = order_item_id
        if weight is not UNSET:
            field_dict["weight"] = weight
        if volumetric_weight is not UNSET:
            field_dict["volumetric_weight"] = volumetric_weight
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if comment is not UNSET:
            field_dict["comment"] = comment
        if courier is not UNSET:
            field_dict["courier"] = courier
        if courier_id is not UNSET:
            field_dict["courier_id"] = courier_id
        if manifest_id is not UNSET:
            field_dict["manifest_id"] = manifest_id
        if manifest_escalate is not UNSET:
            field_dict["manifest_escalate"] = manifest_escalate
        if status is not UNSET:
            field_dict["status"] = status
        if isd_code is not UNSET:
            field_dict["isd_code"] = isd_code
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if pod is not UNSET:
            field_dict["pod"] = pod
        if eway_bill_number is not UNSET:
            field_dict["eway_bill_number"] = eway_bill_number
        if eway_bill_date is not UNSET:
            field_dict["eway_bill_date"] = eway_bill_date
        if length is not UNSET:
            field_dict["length"] = length
        if breadth is not UNSET:
            field_dict["breadth"] = breadth
        if height is not UNSET:
            field_dict["height"] = height
        if rto_initiated_date is not UNSET:
            field_dict["rto_initiated_date"] = rto_initiated_date
        if rto_delivered_date is not UNSET:
            field_dict["rto_delivered_date"] = rto_delivered_date
        if shipped_date is not UNSET:
            field_dict["shipped_date"] = shipped_date
        if package_images is not UNSET:
            field_dict["package_images"] = package_images
        if is_rto is not UNSET:
            field_dict["is_rto"] = is_rto
        if eway_required is not UNSET:
            field_dict["eway_required"] = eway_required
        if invoice_link is not UNSET:
            field_dict["invoice_link"] = invoice_link
        if is_darkstore_courier is not UNSET:
            field_dict["is_darkstore_courier"] = is_darkstore_courier
        if courier_custom_rule is not UNSET:
            field_dict["courier_custom_rule"] = courier_custom_rule
        if is_single_shipment is not UNSET:
            field_dict["is_single_shipment"] = is_single_shipment

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        order_id = d.pop("order_id", UNSET)

        def _parse_order_product_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_product_id = _parse_order_product_id(d.pop("order_product_id", UNSET))


        channel_id = d.pop("channel_id", UNSET)

        code = d.pop("code", UNSET)

        cost = d.pop("cost", UNSET)

        tax = d.pop("tax", UNSET)

        def _parse_awb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        awb = _parse_awb(d.pop("awb", UNSET))


        rto_awb = d.pop("rto_awb", UNSET)

        awb_assign_date = d.pop("awb_assign_date", UNSET)

        etd = d.pop("etd", UNSET)

        delivered_date = d.pop("delivered_date", UNSET)

        quantity = d.pop("quantity", UNSET)

        cod_charges = d.pop("cod_charges", UNSET)

        def _parse_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number = _parse_number(d.pop("number", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_order_item_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_item_id = _parse_order_item_id(d.pop("order_item_id", UNSET))


        weight = d.pop("weight", UNSET)

        volumetric_weight = d.pop("volumetric_weight", UNSET)

        dimensions = d.pop("dimensions", UNSET)

        comment = d.pop("comment", UNSET)

        courier = d.pop("courier", UNSET)

        courier_id = d.pop("courier_id", UNSET)

        manifest_id = d.pop("manifest_id", UNSET)

        manifest_escalate = d.pop("manifest_escalate", UNSET)

        status = d.pop("status", UNSET)

        isd_code = d.pop("isd_code", UNSET)

        created_at = d.pop("created_at", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        pod = d.pop("pod", UNSET)

        eway_bill_number = d.pop("eway_bill_number", UNSET)

        eway_bill_date = d.pop("eway_bill_date", UNSET)

        length = d.pop("length", UNSET)

        breadth = d.pop("breadth", UNSET)

        height = d.pop("height", UNSET)

        rto_initiated_date = d.pop("rto_initiated_date", UNSET)

        rto_delivered_date = d.pop("rto_delivered_date", UNSET)

        shipped_date = d.pop("shipped_date", UNSET)

        package_images = d.pop("package_images", UNSET)

        is_rto = d.pop("is_rto", UNSET)

        eway_required = d.pop("eway_required", UNSET)

        invoice_link = d.pop("invoice_link", UNSET)

        is_darkstore_courier = d.pop("is_darkstore_courier", UNSET)

        courier_custom_rule = d.pop("courier_custom_rule", UNSET)

        is_single_shipment = d.pop("is_single_shipment", UNSET)

        order_shipment = cls(
            id=id,
            order_id=order_id,
            order_product_id=order_product_id,
            channel_id=channel_id,
            code=code,
            cost=cost,
            tax=tax,
            awb=awb,
            rto_awb=rto_awb,
            awb_assign_date=awb_assign_date,
            etd=etd,
            delivered_date=delivered_date,
            quantity=quantity,
            cod_charges=cod_charges,
            number=number,
            name=name,
            order_item_id=order_item_id,
            weight=weight,
            volumetric_weight=volumetric_weight,
            dimensions=dimensions,
            comment=comment,
            courier=courier,
            courier_id=courier_id,
            manifest_id=manifest_id,
            manifest_escalate=manifest_escalate,
            status=status,
            isd_code=isd_code,
            created_at=created_at,
            updated_at=updated_at,
            pod=pod,
            eway_bill_number=eway_bill_number,
            eway_bill_date=eway_bill_date,
            length=length,
            breadth=breadth,
            height=height,
            rto_initiated_date=rto_initiated_date,
            rto_delivered_date=rto_delivered_date,
            shipped_date=shipped_date,
            package_images=package_images,
            is_rto=is_rto,
            eway_required=eway_required,
            invoice_link=invoice_link,
            is_darkstore_courier=is_darkstore_courier,
            courier_custom_rule=courier_custom_rule,
            is_single_shipment=is_single_shipment,
        )


        order_shipment.additional_properties = d
        return order_shipment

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
