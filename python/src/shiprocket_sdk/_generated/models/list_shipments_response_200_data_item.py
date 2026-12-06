from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_shipments_response_200_data_item_charges import ListShipmentsResponse200DataItemCharges
  from ..models.list_shipments_response_200_data_item_products_item import ListShipmentsResponse200DataItemProductsItem





T = TypeVar("T", bound="ListShipmentsResponse200DataItem")



@_attrs_define
class ListShipmentsResponse200DataItem:
    """ 
        Attributes:
            number (str | Unset): Always an empty string: the shipment number is not returned by this listing.
            code (str | Unset): Shipment code, empty string when absent.
            id (int | Unset): Shipment ID.
            order_id (int | Unset): Associated order ID.
            products (list[ListShipmentsResponse200DataItemProductsItem] | Unset):
            awb (str | Unset): AWB code, empty string when unassigned.
            status (str | Unset): Human-readable shipment status via get_status('shipment',...); empty string when status is
                null.
            created_at (str | Unset): Formatted as 'jS M Y h:i A'; empty string when null.
            channel_id (int | Unset):
            channel_name (str | Unset):
            base_channel_code (str | Unset):
            payment_method (str | Unset): Order payment method.
            charges (ListShipmentsResponse200DataItemCharges | Unset):
            qr_code (str | Unset): Payment link saved with the shipment; 'N/A' when the shipment has saved details but no
                payment link.
     """

    number: str | Unset = UNSET
    code: str | Unset = UNSET
    id: int | Unset = UNSET
    order_id: int | Unset = UNSET
    products: list[ListShipmentsResponse200DataItemProductsItem] | Unset = UNSET
    awb: str | Unset = UNSET
    status: str | Unset = UNSET
    created_at: str | Unset = UNSET
    channel_id: int | Unset = UNSET
    channel_name: str | Unset = UNSET
    base_channel_code: str | Unset = UNSET
    payment_method: str | Unset = UNSET
    charges: ListShipmentsResponse200DataItemCharges | Unset = UNSET
    qr_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_shipments_response_200_data_item_charges import ListShipmentsResponse200DataItemCharges # noqa: PLC0415
        from ..models.list_shipments_response_200_data_item_products_item import ListShipmentsResponse200DataItemProductsItem # noqa: PLC0415
        number = self.number

        code = self.code

        id = self.id

        order_id = self.order_id

        products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = []
            for products_item_data in self.products:
                products_item = products_item_data.to_dict()
                products.append(products_item)



        awb = self.awb

        status = self.status

        created_at = self.created_at

        channel_id = self.channel_id

        channel_name = self.channel_name

        base_channel_code = self.base_channel_code

        payment_method = self.payment_method

        charges: dict[str, Any] | Unset = UNSET
        if not isinstance(self.charges, Unset):
            charges = self.charges.to_dict()

        qr_code = self.qr_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if number is not UNSET:
            field_dict["number"] = number
        if code is not UNSET:
            field_dict["code"] = code
        if id is not UNSET:
            field_dict["id"] = id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if products is not UNSET:
            field_dict["products"] = products
        if awb is not UNSET:
            field_dict["awb"] = awb
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name
        if base_channel_code is not UNSET:
            field_dict["base_channel_code"] = base_channel_code
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
        if charges is not UNSET:
            field_dict["charges"] = charges
        if qr_code is not UNSET:
            field_dict["qr_code"] = qr_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_shipments_response_200_data_item_charges import ListShipmentsResponse200DataItemCharges # noqa: PLC0415
        from ..models.list_shipments_response_200_data_item_products_item import ListShipmentsResponse200DataItemProductsItem # noqa: PLC0415
        d = dict(src_dict)
        number = d.pop("number", UNSET)

        code = d.pop("code", UNSET)

        id = d.pop("id", UNSET)

        order_id = d.pop("order_id", UNSET)

        _products = d.pop("products", UNSET)
        products: list[ListShipmentsResponse200DataItemProductsItem] | Unset = UNSET
        if _products is not UNSET:
            products = []
            for products_item_data in _products:
                products_item = ListShipmentsResponse200DataItemProductsItem.from_dict(products_item_data)



                products.append(products_item)


        awb = d.pop("awb", UNSET)

        status = d.pop("status", UNSET)

        created_at = d.pop("created_at", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        channel_name = d.pop("channel_name", UNSET)

        base_channel_code = d.pop("base_channel_code", UNSET)

        payment_method = d.pop("payment_method", UNSET)

        _charges = d.pop("charges", UNSET)
        charges: ListShipmentsResponse200DataItemCharges | Unset
        if isinstance(_charges,  Unset):
            charges = UNSET
        else:
            charges = ListShipmentsResponse200DataItemCharges.from_dict(_charges)




        qr_code = d.pop("qr_code", UNSET)

        list_shipments_response_200_data_item = cls(
            number=number,
            code=code,
            id=id,
            order_id=order_id,
            products=products,
            awb=awb,
            status=status,
            created_at=created_at,
            channel_id=channel_id,
            channel_name=channel_name,
            base_channel_code=base_channel_code,
            payment_method=payment_method,
            charges=charges,
            qr_code=qr_code,
        )


        list_shipments_response_200_data_item.additional_properties = d
        return list_shipments_response_200_data_item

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
