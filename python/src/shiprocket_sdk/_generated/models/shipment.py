from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.shipment_address import ShipmentAddress
  from ..models.shipment_charges import ShipmentCharges
  from ..models.shipment_created_at_type_1 import ShipmentCreatedAtType1
  from ..models.shipment_customer_details_type_0 import ShipmentCustomerDetailsType0
  from ..models.shipment_updated_at_type_1 import ShipmentUpdatedAtType1





T = TypeVar("T", bound="Shipment")



@_attrs_define
class Shipment:
    """ 
        Attributes:
            id (int | Unset): Shipment id.
            order_id (int | Unset): Parent order id.
            channel_id (int | Unset): Sales channel id.
            company_id (int | Unset): Owning company id.
            invoice_no (None | str | Unset): Invoice number.
            invoice_date (None | str | Unset): Invoice date.
            courier (None | str | Unset): Courier name.
            sr_courier_id (int | None | Unset): Shiprocket courier id.
            awb (None | str | Unset): Air waybill number.
            awb_assign_date (None | str | Unset): Date the AWB was assigned.
            pickup_generated_date (None | str | Unset): Date the pickup was generated.
            pickup_token_number (None | str | Unset): Courier pickup token number.
            method (str | Unset): Shipping method.
            weight (str | Unset): Declared weight.
            dimensions (str | Unset): Package dimensions.
            charges (ShipmentCharges | Unset): Billing figures for the shipment's AWB; missing values are rendered as the
                literal string 'N/A'.
            quantity (int | Unset): Item quantity.
            cost (str | Unset): Shipment cost.
            tax (str | Unset): Tax amount.
            cod_charges (int | str | Unset): COD charges on the shipment record.
            total (str | Unset): Shipment total.
            shipping_address (ShipmentAddress | Unset): Shipping address.
            customer_details (None | ShipmentCustomerDetailsType0 | str | Unset): Customer details.
            status (int | Unset): Shipment status code.
            shipped_date (None | str | Unset): Shipped date.
            delivered_date (None | str | Unset): Delivered date.
            returned_date (None | str | Unset): Returned date.
            label_url (None | str | Unset): Shipping label URL.
            manifest_url (None | str | Unset): Manifest URL.
            created_at (ShipmentCreatedAtType1 | str | Unset): Record creation timestamp.
            updated_at (ShipmentUpdatedAtType1 | str | Unset): Record update timestamp.
     """

    id: int | Unset = UNSET
    order_id: int | Unset = UNSET
    channel_id: int | Unset = UNSET
    company_id: int | Unset = UNSET
    invoice_no: None | str | Unset = UNSET
    invoice_date: None | str | Unset = UNSET
    courier: None | str | Unset = UNSET
    sr_courier_id: int | None | Unset = UNSET
    awb: None | str | Unset = UNSET
    awb_assign_date: None | str | Unset = UNSET
    pickup_generated_date: None | str | Unset = UNSET
    pickup_token_number: None | str | Unset = UNSET
    method: str | Unset = UNSET
    weight: str | Unset = UNSET
    dimensions: str | Unset = UNSET
    charges: ShipmentCharges | Unset = UNSET
    quantity: int | Unset = UNSET
    cost: str | Unset = UNSET
    tax: str | Unset = UNSET
    cod_charges: int | str | Unset = UNSET
    total: str | Unset = UNSET
    shipping_address: ShipmentAddress | Unset = UNSET
    customer_details: None | ShipmentCustomerDetailsType0 | str | Unset = UNSET
    status: int | Unset = UNSET
    shipped_date: None | str | Unset = UNSET
    delivered_date: None | str | Unset = UNSET
    returned_date: None | str | Unset = UNSET
    label_url: None | str | Unset = UNSET
    manifest_url: None | str | Unset = UNSET
    created_at: ShipmentCreatedAtType1 | str | Unset = UNSET
    updated_at: ShipmentUpdatedAtType1 | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.shipment_address import ShipmentAddress # noqa: PLC0415
        from ..models.shipment_charges import ShipmentCharges # noqa: PLC0415
        from ..models.shipment_created_at_type_1 import ShipmentCreatedAtType1 # noqa: PLC0415
        from ..models.shipment_customer_details_type_0 import ShipmentCustomerDetailsType0 # noqa: PLC0415
        from ..models.shipment_updated_at_type_1 import ShipmentUpdatedAtType1 # noqa: PLC0415
        id = self.id

        order_id = self.order_id

        channel_id = self.channel_id

        company_id = self.company_id

        invoice_no: None | str | Unset
        if isinstance(self.invoice_no, Unset):
            invoice_no = UNSET
        else:
            invoice_no = self.invoice_no

        invoice_date: None | str | Unset
        if isinstance(self.invoice_date, Unset):
            invoice_date = UNSET
        else:
            invoice_date = self.invoice_date

        courier: None | str | Unset
        if isinstance(self.courier, Unset):
            courier = UNSET
        else:
            courier = self.courier

        sr_courier_id: int | None | Unset
        if isinstance(self.sr_courier_id, Unset):
            sr_courier_id = UNSET
        else:
            sr_courier_id = self.sr_courier_id

        awb: None | str | Unset
        if isinstance(self.awb, Unset):
            awb = UNSET
        else:
            awb = self.awb

        awb_assign_date: None | str | Unset
        if isinstance(self.awb_assign_date, Unset):
            awb_assign_date = UNSET
        else:
            awb_assign_date = self.awb_assign_date

        pickup_generated_date: None | str | Unset
        if isinstance(self.pickup_generated_date, Unset):
            pickup_generated_date = UNSET
        else:
            pickup_generated_date = self.pickup_generated_date

        pickup_token_number: None | str | Unset
        if isinstance(self.pickup_token_number, Unset):
            pickup_token_number = UNSET
        else:
            pickup_token_number = self.pickup_token_number

        method = self.method

        weight = self.weight

        dimensions = self.dimensions

        charges: dict[str, Any] | Unset = UNSET
        if not isinstance(self.charges, Unset):
            charges = self.charges.to_dict()

        quantity = self.quantity

        cost = self.cost

        tax = self.tax

        cod_charges: int | str | Unset
        if isinstance(self.cod_charges, Unset):
            cod_charges = UNSET
        else:
            cod_charges = self.cod_charges

        total = self.total

        shipping_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipping_address, Unset):
            shipping_address = self.shipping_address.to_dict()

        customer_details: dict[str, Any] | None | str | Unset
        if isinstance(self.customer_details, Unset):
            customer_details = UNSET
        elif isinstance(self.customer_details, ShipmentCustomerDetailsType0):
            customer_details = self.customer_details.to_dict()
        else:
            customer_details = self.customer_details

        status = self.status

        shipped_date: None | str | Unset
        if isinstance(self.shipped_date, Unset):
            shipped_date = UNSET
        else:
            shipped_date = self.shipped_date

        delivered_date: None | str | Unset
        if isinstance(self.delivered_date, Unset):
            delivered_date = UNSET
        else:
            delivered_date = self.delivered_date

        returned_date: None | str | Unset
        if isinstance(self.returned_date, Unset):
            returned_date = UNSET
        else:
            returned_date = self.returned_date

        label_url: None | str | Unset
        if isinstance(self.label_url, Unset):
            label_url = UNSET
        else:
            label_url = self.label_url

        manifest_url: None | str | Unset
        if isinstance(self.manifest_url, Unset):
            manifest_url = UNSET
        else:
            manifest_url = self.manifest_url

        created_at: dict[str, Any] | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, ShipmentCreatedAtType1):
            created_at = self.created_at.to_dict()
        else:
            created_at = self.created_at

        updated_at: dict[str, Any] | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, ShipmentUpdatedAtType1):
            updated_at = self.updated_at.to_dict()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if company_id is not UNSET:
            field_dict["company_id"] = company_id
        if invoice_no is not UNSET:
            field_dict["invoice_no"] = invoice_no
        if invoice_date is not UNSET:
            field_dict["invoice_date"] = invoice_date
        if courier is not UNSET:
            field_dict["courier"] = courier
        if sr_courier_id is not UNSET:
            field_dict["sr_courier_id"] = sr_courier_id
        if awb is not UNSET:
            field_dict["awb"] = awb
        if awb_assign_date is not UNSET:
            field_dict["awb_assign_date"] = awb_assign_date
        if pickup_generated_date is not UNSET:
            field_dict["pickup_generated_date"] = pickup_generated_date
        if pickup_token_number is not UNSET:
            field_dict["pickup_token_number"] = pickup_token_number
        if method is not UNSET:
            field_dict["method"] = method
        if weight is not UNSET:
            field_dict["weight"] = weight
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if charges is not UNSET:
            field_dict["charges"] = charges
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if cost is not UNSET:
            field_dict["cost"] = cost
        if tax is not UNSET:
            field_dict["tax"] = tax
        if cod_charges is not UNSET:
            field_dict["cod_charges"] = cod_charges
        if total is not UNSET:
            field_dict["total"] = total
        if shipping_address is not UNSET:
            field_dict["shipping_address"] = shipping_address
        if customer_details is not UNSET:
            field_dict["customer_details"] = customer_details
        if status is not UNSET:
            field_dict["status"] = status
        if shipped_date is not UNSET:
            field_dict["shipped_date"] = shipped_date
        if delivered_date is not UNSET:
            field_dict["delivered_date"] = delivered_date
        if returned_date is not UNSET:
            field_dict["returned_date"] = returned_date
        if label_url is not UNSET:
            field_dict["label_url"] = label_url
        if manifest_url is not UNSET:
            field_dict["manifest_url"] = manifest_url
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shipment_address import ShipmentAddress # noqa: PLC0415
        from ..models.shipment_charges import ShipmentCharges # noqa: PLC0415
        from ..models.shipment_created_at_type_1 import ShipmentCreatedAtType1 # noqa: PLC0415
        from ..models.shipment_customer_details_type_0 import ShipmentCustomerDetailsType0 # noqa: PLC0415
        from ..models.shipment_updated_at_type_1 import ShipmentUpdatedAtType1 # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        order_id = d.pop("order_id", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        company_id = d.pop("company_id", UNSET)

        def _parse_invoice_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_no = _parse_invoice_no(d.pop("invoice_no", UNSET))


        def _parse_invoice_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_date = _parse_invoice_date(d.pop("invoice_date", UNSET))


        def _parse_courier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        courier = _parse_courier(d.pop("courier", UNSET))


        def _parse_sr_courier_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sr_courier_id = _parse_sr_courier_id(d.pop("sr_courier_id", UNSET))


        def _parse_awb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        awb = _parse_awb(d.pop("awb", UNSET))


        def _parse_awb_assign_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        awb_assign_date = _parse_awb_assign_date(d.pop("awb_assign_date", UNSET))


        def _parse_pickup_generated_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pickup_generated_date = _parse_pickup_generated_date(d.pop("pickup_generated_date", UNSET))


        def _parse_pickup_token_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pickup_token_number = _parse_pickup_token_number(d.pop("pickup_token_number", UNSET))


        method = d.pop("method", UNSET)

        weight = d.pop("weight", UNSET)

        dimensions = d.pop("dimensions", UNSET)

        _charges = d.pop("charges", UNSET)
        charges: ShipmentCharges | Unset
        if isinstance(_charges,  Unset):
            charges = UNSET
        else:
            charges = ShipmentCharges.from_dict(_charges)




        quantity = d.pop("quantity", UNSET)

        cost = d.pop("cost", UNSET)

        tax = d.pop("tax", UNSET)

        def _parse_cod_charges(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        cod_charges = _parse_cod_charges(d.pop("cod_charges", UNSET))


        total = d.pop("total", UNSET)

        _shipping_address = d.pop("shipping_address", UNSET)
        shipping_address: ShipmentAddress | Unset
        if isinstance(_shipping_address,  Unset):
            shipping_address = UNSET
        else:
            shipping_address = ShipmentAddress.from_dict(_shipping_address)




        def _parse_customer_details(data: object) -> None | ShipmentCustomerDetailsType0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                customer_details_type_0 = ShipmentCustomerDetailsType0.from_dict(data)



                return customer_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ShipmentCustomerDetailsType0 | str | Unset, data)

        customer_details = _parse_customer_details(d.pop("customer_details", UNSET))


        status = d.pop("status", UNSET)

        def _parse_shipped_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shipped_date = _parse_shipped_date(d.pop("shipped_date", UNSET))


        def _parse_delivered_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivered_date = _parse_delivered_date(d.pop("delivered_date", UNSET))


        def _parse_returned_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        returned_date = _parse_returned_date(d.pop("returned_date", UNSET))


        def _parse_label_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_url = _parse_label_url(d.pop("label_url", UNSET))


        def _parse_manifest_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        manifest_url = _parse_manifest_url(d.pop("manifest_url", UNSET))


        def _parse_created_at(data: object) -> ShipmentCreatedAtType1 | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                created_at_type_1 = ShipmentCreatedAtType1.from_dict(data)



                return created_at_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ShipmentCreatedAtType1 | str | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))


        def _parse_updated_at(data: object) -> ShipmentUpdatedAtType1 | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                updated_at_type_1 = ShipmentUpdatedAtType1.from_dict(data)



                return updated_at_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ShipmentUpdatedAtType1 | str | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))


        shipment = cls(
            id=id,
            order_id=order_id,
            channel_id=channel_id,
            company_id=company_id,
            invoice_no=invoice_no,
            invoice_date=invoice_date,
            courier=courier,
            sr_courier_id=sr_courier_id,
            awb=awb,
            awb_assign_date=awb_assign_date,
            pickup_generated_date=pickup_generated_date,
            pickup_token_number=pickup_token_number,
            method=method,
            weight=weight,
            dimensions=dimensions,
            charges=charges,
            quantity=quantity,
            cost=cost,
            tax=tax,
            cod_charges=cod_charges,
            total=total,
            shipping_address=shipping_address,
            customer_details=customer_details,
            status=status,
            shipped_date=shipped_date,
            delivered_date=delivered_date,
            returned_date=returned_date,
            label_url=label_url,
            manifest_url=manifest_url,
            created_at=created_at,
            updated_at=updated_at,
        )


        shipment.additional_properties = d
        return shipment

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
