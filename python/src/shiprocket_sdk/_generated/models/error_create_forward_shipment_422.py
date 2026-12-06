from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_create_forward_shipment_422_status_code import check_error_create_forward_shipment_422_status_code
from ..models.error_create_forward_shipment_422_status_code import ErrorCreateForwardShipment422StatusCode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.error_create_forward_shipment_422_errors import ErrorCreateForwardShipment422Errors





T = TypeVar("T", bound="ErrorCreateForwardShipment422")



@_attrs_define
class ErrorCreateForwardShipment422:
    """ 
        Attributes:
            message (str):
            errors (ErrorCreateForwardShipment422Errors):
            status_code (ErrorCreateForwardShipment422StatusCode):
            expiry_by (str | Unset): Payment link expiry, only for the Indian Oil pending-payment case.
     """

    message: str
    errors: ErrorCreateForwardShipment422Errors
    status_code: ErrorCreateForwardShipment422StatusCode
    expiry_by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_create_forward_shipment_422_errors import ErrorCreateForwardShipment422Errors # noqa: PLC0415
        message = self.message

        errors = self.errors.to_dict()

        status_code: int = self.status_code

        expiry_by = self.expiry_by


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "message": message,
            "errors": errors,
            "status_code": status_code,
        })
        if expiry_by is not UNSET:
            field_dict["expiry_by"] = expiry_by

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_create_forward_shipment_422_errors import ErrorCreateForwardShipment422Errors # noqa: PLC0415
        d = dict(src_dict)
        message = d.pop("message")

        errors = ErrorCreateForwardShipment422Errors.from_dict(d.pop("errors"))




        status_code = check_error_create_forward_shipment_422_status_code(d.pop("status_code"))




        expiry_by = d.pop("expiry_by", UNSET)

        error_create_forward_shipment_422 = cls(
            message=message,
            errors=errors,
            status_code=status_code,
            expiry_by=expiry_by,
        )


        error_create_forward_shipment_422.additional_properties = d
        return error_create_forward_shipment_422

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
