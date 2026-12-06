from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GenerateInvoiceBody")



@_attrs_define
class GenerateInvoiceBody:
    """ 
        Attributes:
            ids (list[int]): The Shiprocket order id of the orders whose invoices are to be created. Multiple ids can be
                passed together as an array. Send at least one id (an empty list answers 400 'Order ids required.'); a JSON-
                encoded string of ids is also accepted.
            order_type (str | Unset): When 'b2b' together with `use_shiprocket_invoice=0`, the request is routed to the B2B
                invoice generator.
            use_shiprocket_invoice (int | Unset): For B2B orders, 0 uses the seller's own invoice instead of the Shiprocket
                invoice.
     """

    ids: list[int]
    order_type: str | Unset = UNSET
    use_shiprocket_invoice: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ids = self.ids



        order_type = self.order_type

        use_shiprocket_invoice = self.use_shiprocket_invoice


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ids": ids,
        })
        if order_type is not UNSET:
            field_dict["order_type"] = order_type
        if use_shiprocket_invoice is not UNSET:
            field_dict["use_shiprocket_invoice"] = use_shiprocket_invoice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ids = cast(list[int], d.pop("ids"))


        order_type = d.pop("order_type", UNSET)

        use_shiprocket_invoice = d.pop("use_shiprocket_invoice", UNSET)

        generate_invoice_body = cls(
            ids=ids,
            order_type=order_type,
            use_shiprocket_invoice=use_shiprocket_invoice,
        )


        generate_invoice_body.additional_properties = d
        return generate_invoice_body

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
