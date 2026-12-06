from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.generate_invoice_response_200_not_created_type_0 import GenerateInvoiceResponse200NotCreatedType0





T = TypeVar("T", bound="GenerateInvoiceResponse200")



@_attrs_define
class GenerateInvoiceResponse200:
    """ 
        Attributes:
            is_invoice_created (bool | Unset): true when a PDF was produced. When no invoice could be created the API
                answers 400 with this flag false.
            invoice_url (str | Unset): Download URL of the generated invoice PDF (present when is_invoice_created=true).
            not_created (GenerateInvoiceResponse200NotCreatedType0 | list[Any] | Unset): Map of order_id → failure details
                for orders that could not be invoiced.
            irn_no (str | Unset): E-invoice IRN number when available for the shipment; empty string otherwise.
     """

    is_invoice_created: bool | Unset = UNSET
    invoice_url: str | Unset = UNSET
    not_created: GenerateInvoiceResponse200NotCreatedType0 | list[Any] | Unset = UNSET
    irn_no: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generate_invoice_response_200_not_created_type_0 import GenerateInvoiceResponse200NotCreatedType0 # noqa: PLC0415
        is_invoice_created = self.is_invoice_created

        invoice_url = self.invoice_url

        not_created: dict[str, Any] | list[Any] | Unset
        if isinstance(self.not_created, Unset):
            not_created = UNSET
        elif isinstance(self.not_created, GenerateInvoiceResponse200NotCreatedType0):
            not_created = self.not_created.to_dict()
        else:
            not_created = self.not_created




        irn_no = self.irn_no


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if is_invoice_created is not UNSET:
            field_dict["is_invoice_created"] = is_invoice_created
        if invoice_url is not UNSET:
            field_dict["invoice_url"] = invoice_url
        if not_created is not UNSET:
            field_dict["not_created"] = not_created
        if irn_no is not UNSET:
            field_dict["irn_no"] = irn_no

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generate_invoice_response_200_not_created_type_0 import GenerateInvoiceResponse200NotCreatedType0 # noqa: PLC0415
        d = dict(src_dict)
        is_invoice_created = d.pop("is_invoice_created", UNSET)

        invoice_url = d.pop("invoice_url", UNSET)

        def _parse_not_created(data: object) -> GenerateInvoiceResponse200NotCreatedType0 | list[Any] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                not_created_type_0 = GenerateInvoiceResponse200NotCreatedType0.from_dict(data)



                return not_created_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            not_created_type_1 = cast(list[Any], data)

            return not_created_type_1

        not_created = _parse_not_created(d.pop("not_created", UNSET))


        irn_no = d.pop("irn_no", UNSET)

        generate_invoice_response_200 = cls(
            is_invoice_created=is_invoice_created,
            invoice_url=invoice_url,
            not_created=not_created,
            irn_no=irn_no,
        )


        generate_invoice_response_200.additional_properties = d
        return generate_invoice_response_200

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
