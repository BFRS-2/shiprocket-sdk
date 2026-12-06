from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GenerateAuthTokenResponse200")



@_attrs_define
class GenerateAuthTokenResponse200:
    """ 
        Attributes:
            id (int): Numeric id of the API user.
            first_name (str):
            last_name (str):
            email (str):
            company_id (int): Your Shiprocket company id.
            created_at (str): When the API user was created, `YYYY-MM-DD HH:mm:ss` (IST).
            token (str): JWT to send as `Authorization: Bearer <token>`.
     """

    id: int
    first_name: str
    last_name: str
    email: str
    company_id: int
    created_at: str
    token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        first_name = self.first_name

        last_name = self.last_name

        email = self.email

        company_id = self.company_id

        created_at = self.created_at

        token = self.token


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "company_id": company_id,
            "created_at": created_at,
            "token": token,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        first_name = d.pop("first_name")

        last_name = d.pop("last_name")

        email = d.pop("email")

        company_id = d.pop("company_id")

        created_at = d.pop("created_at")

        token = d.pop("token")

        generate_auth_token_response_200 = cls(
            id=id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            company_id=company_id,
            created_at=created_at,
            token=token,
        )


        generate_auth_token_response_200.additional_properties = d
        return generate_auth_token_response_200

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
