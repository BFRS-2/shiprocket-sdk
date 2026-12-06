from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.error_assign_international_awb_424_errors import ErrorAssignInternationalAwb424Errors





T = TypeVar("T", bound="ErrorAssignInternationalAwb424")



@_attrs_define
class ErrorAssignInternationalAwb424:
    """ 
        Attributes:
            message (str | Unset): "Please fix following error(s)"
            errors (ErrorAssignInternationalAwb424Errors | Unset): Error-key-to-message map from the external_errors
                translation file.
            status_code (int | Unset): 424
            error_code (int | Unset): Domain error code, e.g. 635 for kyc_incomplete.
     """

    message: str | Unset = UNSET
    errors: ErrorAssignInternationalAwb424Errors | Unset = UNSET
    status_code: int | Unset = UNSET
    error_code: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_assign_international_awb_424_errors import ErrorAssignInternationalAwb424Errors # noqa: PLC0415
        message = self.message

        errors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors.to_dict()

        status_code = self.status_code

        error_code = self.error_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message is not UNSET:
            field_dict["message"] = message
        if errors is not UNSET:
            field_dict["errors"] = errors
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if error_code is not UNSET:
            field_dict["error_code"] = error_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_assign_international_awb_424_errors import ErrorAssignInternationalAwb424Errors # noqa: PLC0415
        d = dict(src_dict)
        message = d.pop("message", UNSET)

        _errors = d.pop("errors", UNSET)
        errors: ErrorAssignInternationalAwb424Errors | Unset
        if isinstance(_errors,  Unset):
            errors = UNSET
        else:
            errors = ErrorAssignInternationalAwb424Errors.from_dict(_errors)




        status_code = d.pop("status_code", UNSET)

        error_code = d.pop("error_code", UNSET)

        error_assign_international_awb_424 = cls(
            message=message,
            errors=errors,
            status_code=status_code,
            error_code=error_code,
        )


        error_assign_international_awb_424.additional_properties = d
        return error_assign_international_awb_424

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
