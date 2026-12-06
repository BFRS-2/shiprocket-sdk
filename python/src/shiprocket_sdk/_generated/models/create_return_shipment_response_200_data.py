from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_return_shipment_response_200_data_errors import CreateReturnShipmentResponse200DataErrors
  from ..models.create_return_shipment_response_200_data_return_details import CreateReturnShipmentResponse200DataReturnDetails





T = TypeVar("T", bound="CreateReturnShipmentResponse200Data")



@_attrs_define
class CreateReturnShipmentResponse200Data:
    """ Present when status=0 due to a step failure inside the wrapper.

        Attributes:
            action (str | Unset): The step that failed.
            error_message (str | Unset):
            errors (CreateReturnShipmentResponse200DataErrors | Unset): Field-level errors, when the failure carries them.
            return_details (CreateReturnShipmentResponse200DataReturnDetails | Unset):
     """

    action: str | Unset = UNSET
    error_message: str | Unset = UNSET
    errors: CreateReturnShipmentResponse200DataErrors | Unset = UNSET
    return_details: CreateReturnShipmentResponse200DataReturnDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_return_shipment_response_200_data_errors import CreateReturnShipmentResponse200DataErrors # noqa: PLC0415
        from ..models.create_return_shipment_response_200_data_return_details import CreateReturnShipmentResponse200DataReturnDetails # noqa: PLC0415
        action = self.action

        error_message = self.error_message

        errors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors.to_dict()

        return_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_details, Unset):
            return_details = self.return_details.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if action is not UNSET:
            field_dict["action"] = action
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if errors is not UNSET:
            field_dict["errors"] = errors
        if return_details is not UNSET:
            field_dict["return_details"] = return_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_return_shipment_response_200_data_errors import CreateReturnShipmentResponse200DataErrors # noqa: PLC0415
        from ..models.create_return_shipment_response_200_data_return_details import CreateReturnShipmentResponse200DataReturnDetails # noqa: PLC0415
        d = dict(src_dict)
        action = d.pop("action", UNSET)

        error_message = d.pop("error_message", UNSET)

        _errors = d.pop("errors", UNSET)
        errors: CreateReturnShipmentResponse200DataErrors | Unset
        if isinstance(_errors,  Unset):
            errors = UNSET
        else:
            errors = CreateReturnShipmentResponse200DataErrors.from_dict(_errors)




        _return_details = d.pop("return_details", UNSET)
        return_details: CreateReturnShipmentResponse200DataReturnDetails | Unset
        if isinstance(_return_details,  Unset):
            return_details = UNSET
        else:
            return_details = CreateReturnShipmentResponse200DataReturnDetails.from_dict(_return_details)




        create_return_shipment_response_200_data = cls(
            action=action,
            error_message=error_message,
            errors=errors,
            return_details=return_details,
        )


        create_return_shipment_response_200_data.additional_properties = d
        return create_return_shipment_response_200_data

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
