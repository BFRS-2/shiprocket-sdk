from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.assign_awb_body_status import AssignAwbBodyStatus
from ..models.assign_awb_body_status import check_assign_awb_body_status
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AssignAwbBody")



@_attrs_define
class AssignAwbBody:
    """ 
        Attributes:
            is_return (int): Whether the order is return order or not. 1 in case of Yes and 0 for No. Shiprocket also works
                this out from the order itself.
            shipment_id (int | list[int] | Unset): The shipment id of the order you want to create the AWB for. Required
                unless order_id is sent.
            courier_id (int | Unset): The courier id of the courier service you want to select. The default courier is
                selected in case no id is specified.
            status (AssignAwbBodyStatus | Unset): Use this to change the courier of a shipment. Value: reassign. At most
                three AWB assignments per shipment per calendar day are allowed, counting the first assignment and each
                reassignment; a further reassignment is refused until the next day. Omit for a first assignment.
            order_id (int | list[int] | Unset): Shiprocket order id to assign the AWB for; a shipment is created for the
                order when it has none. One order per request. Required when `shipment_id` is absent.
            is_rto_same (bool | Unset): Send `false` to ship with a different RTO (return-to-origin) address. The selected
                courier must support a separate RTO address and the pickup location must have one configured; otherwise the API
                answers 400.
            is_insurance_opt (bool | Unset): Opt the shipment in to shipment insurance. Applied only when the order value is
                inside the insurable range; otherwise the flag is ignored. May depend on your account settings.
            channel_order_id (list[str] | Unset): Your channel order ids, as an array of strings, resolved to orders of your
                account (a plain string is ignored).
            is_barcode (bool | Unset): Send `true` to also receive `response.data.awb_barcode`, a base64-encoded PNG of the
                AWB barcode (Code 128).
     """

    is_return: int
    shipment_id: int | list[int] | Unset = UNSET
    courier_id: int | Unset = UNSET
    status: AssignAwbBodyStatus | Unset = UNSET
    order_id: int | list[int] | Unset = UNSET
    is_rto_same: bool | Unset = UNSET
    is_insurance_opt: bool | Unset = UNSET
    channel_order_id: list[str] | Unset = UNSET
    is_barcode: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        is_return = self.is_return

        shipment_id: int | list[int] | Unset
        if isinstance(self.shipment_id, Unset):
            shipment_id = UNSET
        elif isinstance(self.shipment_id, list):
            shipment_id = self.shipment_id


        else:
            shipment_id = self.shipment_id

        courier_id = self.courier_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        order_id: int | list[int] | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        elif isinstance(self.order_id, list):
            order_id = self.order_id


        else:
            order_id = self.order_id

        is_rto_same = self.is_rto_same

        is_insurance_opt = self.is_insurance_opt

        channel_order_id: list[str] | Unset = UNSET
        if not isinstance(self.channel_order_id, Unset):
            channel_order_id = self.channel_order_id



        is_barcode = self.is_barcode


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "is_return": is_return,
        })
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if courier_id is not UNSET:
            field_dict["courier_id"] = courier_id
        if status is not UNSET:
            field_dict["status"] = status
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if is_rto_same is not UNSET:
            field_dict["is_rto_same"] = is_rto_same
        if is_insurance_opt is not UNSET:
            field_dict["is_insurance_opt"] = is_insurance_opt
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if is_barcode is not UNSET:
            field_dict["is_barcode"] = is_barcode

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_return = d.pop("is_return")

        def _parse_shipment_id(data: object) -> int | list[int] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shipment_id_type_1 = cast(list[int], data)

                return shipment_id_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | list[int] | Unset, data)

        shipment_id = _parse_shipment_id(d.pop("shipment_id", UNSET))


        courier_id = d.pop("courier_id", UNSET)

        _status = d.pop("status", UNSET)
        status: AssignAwbBodyStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_assign_awb_body_status(_status)




        def _parse_order_id(data: object) -> int | list[int] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                order_id_type_1 = cast(list[int], data)

                return order_id_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | list[int] | Unset, data)

        order_id = _parse_order_id(d.pop("order_id", UNSET))


        is_rto_same = d.pop("is_rto_same", UNSET)

        is_insurance_opt = d.pop("is_insurance_opt", UNSET)

        channel_order_id = cast(list[str], d.pop("channel_order_id", UNSET))


        is_barcode = d.pop("is_barcode", UNSET)

        assign_awb_body = cls(
            is_return=is_return,
            shipment_id=shipment_id,
            courier_id=courier_id,
            status=status,
            order_id=order_id,
            is_rto_same=is_rto_same,
            is_insurance_opt=is_insurance_opt,
            channel_order_id=channel_order_id,
            is_barcode=is_barcode,
        )


        assign_awb_body.additional_properties = d
        return assign_awb_body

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
