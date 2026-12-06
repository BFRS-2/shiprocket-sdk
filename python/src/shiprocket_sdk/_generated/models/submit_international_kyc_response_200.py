from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.submit_international_kyc_response_200_status_code import check_submit_international_kyc_response_200_status_code
from ..models.submit_international_kyc_response_200_status_code import SubmitInternationalKycResponse200StatusCode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.submit_international_kyc_response_200_errors_type_2 import SubmitInternationalKycResponse200ErrorsType2





T = TypeVar("T", bound="SubmitInternationalKycResponse200")



@_attrs_define
class SubmitInternationalKycResponse200:
    """ 
        Attributes:
            success (bool | Unset): Present and true only on the success branch; omitted entirely on the failure branch.
            message (str | Unset): 'Document is successfully updated!' on success, or 'Kyc failed! ('Kyc already done' and
                'Kyc failed please connect with the technical team ' exist only in the unreachable legacy branch.)
            status_code (SubmitInternationalKycResponse200StatusCode | Unset): In-body outcome code: 200 when the KYC
                service accepted the submission, 422 when it rejected it.
            errors (list[str] | str | SubmitInternationalKycResponse200ErrorsType2 | Unset): Rejection detail relayed from
                the KYC service (empty list when there is none). Its shape is decided by that service.
     """

    success: bool | Unset = UNSET
    message: str | Unset = UNSET
    status_code: SubmitInternationalKycResponse200StatusCode | Unset = UNSET
    errors: list[str] | str | SubmitInternationalKycResponse200ErrorsType2 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.submit_international_kyc_response_200_errors_type_2 import SubmitInternationalKycResponse200ErrorsType2 # noqa: PLC0415
        success = self.success

        message = self.message

        status_code: int | Unset = UNSET
        if not isinstance(self.status_code, Unset):
            status_code = self.status_code


        errors: dict[str, Any] | list[str] | str | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, list):
            errors = self.errors


        elif isinstance(self.errors, SubmitInternationalKycResponse200ErrorsType2):
            errors = self.errors.to_dict()
        else:
            errors = self.errors


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if success is not UNSET:
            field_dict["success"] = success
        if message is not UNSET:
            field_dict["message"] = message
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if errors is not UNSET:
            field_dict["errors"] = errors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_international_kyc_response_200_errors_type_2 import SubmitInternationalKycResponse200ErrorsType2 # noqa: PLC0415
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        message = d.pop("message", UNSET)

        _status_code = d.pop("status_code", UNSET)
        status_code: SubmitInternationalKycResponse200StatusCode | Unset
        if isinstance(_status_code,  Unset):
            status_code = UNSET
        else:
            status_code = check_submit_international_kyc_response_200_status_code(_status_code)




        def _parse_errors(data: object) -> list[str] | str | SubmitInternationalKycResponse200ErrorsType2 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                errors_type_1 = cast(list[str], data)

                return errors_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                errors_type_2 = SubmitInternationalKycResponse200ErrorsType2.from_dict(data)



                return errors_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | str | SubmitInternationalKycResponse200ErrorsType2 | Unset, data)

        errors = _parse_errors(d.pop("errors", UNSET))


        submit_international_kyc_response_200 = cls(
            success=success,
            message=message,
            status_code=status_code,
            errors=errors,
        )


        submit_international_kyc_response_200.additional_properties = d
        return submit_international_kyc_response_200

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
