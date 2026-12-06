from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.error_generate_invoice_400_not_created_type_0 import ErrorGenerateInvoice400NotCreatedType0





T = TypeVar("T", bound="ErrorGenerateInvoice400")



@_attrs_define
class ErrorGenerateInvoice400:
    """ 
        Attributes:
            message (str | Unset): e.g. 'Order ids required.', 'awb not found.', 'tracking ids required.', 'No pending
                Shipment Found', 'Order ids not found for applied filters.'
            status_code (int | Unset):
            is_invoice_created (bool | Unset): false (only in the no-invoice-created variant).
            not_created (ErrorGenerateInvoice400NotCreatedType0 | list[Any] | Unset): Map from order_id to failure details
                for the shipments that prevented invoice generation.
            irn_no (str | Unset): Always an empty string on this status.
     """

    message: str | Unset = UNSET
    status_code: int | Unset = UNSET
    is_invoice_created: bool | Unset = UNSET
    not_created: ErrorGenerateInvoice400NotCreatedType0 | list[Any] | Unset = UNSET
    irn_no: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_generate_invoice_400_not_created_type_0 import ErrorGenerateInvoice400NotCreatedType0 # noqa: PLC0415
        message = self.message

        status_code = self.status_code

        is_invoice_created = self.is_invoice_created

        not_created: dict[str, Any] | list[Any] | Unset
        if isinstance(self.not_created, Unset):
            not_created = UNSET
        elif isinstance(self.not_created, ErrorGenerateInvoice400NotCreatedType0):
            not_created = self.not_created.to_dict()
        else:
            not_created = self.not_created




        irn_no = self.irn_no


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message is not UNSET:
            field_dict["message"] = message
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if is_invoice_created is not UNSET:
            field_dict["is_invoice_created"] = is_invoice_created
        if not_created is not UNSET:
            field_dict["not_created"] = not_created
        if irn_no is not UNSET:
            field_dict["irn_no"] = irn_no

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_generate_invoice_400_not_created_type_0 import ErrorGenerateInvoice400NotCreatedType0 # noqa: PLC0415
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        status_code = d.pop("status_code", UNSET)

        is_invoice_created = d.pop("is_invoice_created", UNSET)

        def _parse_not_created(data: object) -> ErrorGenerateInvoice400NotCreatedType0 | list[Any] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                not_created_type_0 = ErrorGenerateInvoice400NotCreatedType0.from_dict(data)



                return not_created_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            not_created_type_1 = cast(list[Any], data)

            return not_created_type_1

        not_created = _parse_not_created(d.pop("not_created", UNSET))


        irn_no = d.pop("irn_no", UNSET)

        error_generate_invoice_400 = cls(
            message=message,
            status_code=status_code,
            is_invoice_created=is_invoice_created,
            not_created=not_created,
            irn_no=irn_no,
        )


        error_generate_invoice_400.additional_properties = d
        return error_generate_invoice_400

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
