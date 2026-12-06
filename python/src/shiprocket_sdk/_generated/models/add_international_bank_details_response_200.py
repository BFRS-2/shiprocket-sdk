from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.add_international_bank_details_response_200_data import AddInternationalBankDetailsResponse200Data





T = TypeVar("T", bound="AddInternationalBankDetailsResponse200")



@_attrs_define
class AddInternationalBankDetailsResponse200:
    """ 
        Attributes:
            success (bool | Unset):
            status_code (int | Unset): Application-level status code carried inside the body on the legacy path: 200 on
                success, 422 on the caught-exception path.
            errors (list[Any] | Unset): Always an empty array on the legacy path.
            message (str | Unset): 'BankDetails is successfully updated!' on success, or 'External Add Bank Details failed.
                please connect with the technical team' on the caught-exception path.
            data (AddInternationalBankDetailsResponse200Data | Unset): New KYC flow only; passed through from the KYC
                service response.
            code (int | Unset): New KYC flow only; the KYC service's status_code, returned as code and used as the HTTP
                status.
     """

    success: bool | Unset = UNSET
    status_code: int | Unset = UNSET
    errors: list[Any] | Unset = UNSET
    message: str | Unset = UNSET
    data: AddInternationalBankDetailsResponse200Data | Unset = UNSET
    code: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.add_international_bank_details_response_200_data import AddInternationalBankDetailsResponse200Data # noqa: PLC0415
        success = self.success

        status_code = self.status_code

        errors: list[Any] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors



        message = self.message

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        code = self.code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if success is not UNSET:
            field_dict["success"] = success
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if errors is not UNSET:
            field_dict["errors"] = errors
        if message is not UNSET:
            field_dict["message"] = message
        if data is not UNSET:
            field_dict["data"] = data
        if code is not UNSET:
            field_dict["code"] = code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_international_bank_details_response_200_data import AddInternationalBankDetailsResponse200Data # noqa: PLC0415
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        status_code = d.pop("status_code", UNSET)

        errors = cast(list[Any], d.pop("errors", UNSET))


        message = d.pop("message", UNSET)

        _data = d.pop("data", UNSET)
        data: AddInternationalBankDetailsResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = AddInternationalBankDetailsResponse200Data.from_dict(_data)




        code = d.pop("code", UNSET)

        add_international_bank_details_response_200 = cls(
            success=success,
            status_code=status_code,
            errors=errors,
            message=message,
            data=data,
            code=code,
        )


        add_international_bank_details_response_200.additional_properties = d
        return add_international_bank_details_response_200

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
