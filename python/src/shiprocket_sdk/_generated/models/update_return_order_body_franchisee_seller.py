from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_return_order_body_franchisee_seller_documents_item import UpdateReturnOrderBodyFranchiseeSellerDocumentsItem





T = TypeVar("T", bound="UpdateReturnOrderBodyFranchiseeSeller")



@_attrs_define
class UpdateReturnOrderBodyFranchiseeSeller:
    """ Franchisee seller details stored with the international order.

        Attributes:
            name (str | Unset): Franchisee seller name.
            address_line_1 (str | Unset): Franchisee address line 1.
            address_line_2 (str | Unset): Franchisee address line 2.
            city (str | Unset): Franchisee city.
            state (str | Unset): Franchisee state.
            country (str | Unset): Franchisee country.
            pin_code (str | Unset): Franchisee postal code.
            email (str | Unset): Franchisee contact email.
            phone (str | Unset): Franchisee contact phone.
            documents (list[UpdateReturnOrderBodyFranchiseeSellerDocumentsItem] | Unset): Franchisee KYC documents.
            bank_detail (list[str] | Unset): Franchisee bank account details.
     """

    name: str | Unset = UNSET
    address_line_1: str | Unset = UNSET
    address_line_2: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    country: str | Unset = UNSET
    pin_code: str | Unset = UNSET
    email: str | Unset = UNSET
    phone: str | Unset = UNSET
    documents: list[UpdateReturnOrderBodyFranchiseeSellerDocumentsItem] | Unset = UNSET
    bank_detail: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_return_order_body_franchisee_seller_documents_item import UpdateReturnOrderBodyFranchiseeSellerDocumentsItem # noqa: PLC0415
        name = self.name

        address_line_1 = self.address_line_1

        address_line_2 = self.address_line_2

        city = self.city

        state = self.state

        country = self.country

        pin_code = self.pin_code

        email = self.email

        phone = self.phone

        documents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.documents, Unset):
            documents = []
            for documents_item_data in self.documents:
                documents_item = documents_item_data.to_dict()
                documents.append(documents_item)



        bank_detail: list[str] | Unset = UNSET
        if not isinstance(self.bank_detail, Unset):
            bank_detail = self.bank_detail




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if address_line_1 is not UNSET:
            field_dict["address_line_1"] = address_line_1
        if address_line_2 is not UNSET:
            field_dict["address_line_2"] = address_line_2
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if country is not UNSET:
            field_dict["country"] = country
        if pin_code is not UNSET:
            field_dict["pin_code"] = pin_code
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if documents is not UNSET:
            field_dict["documents"] = documents
        if bank_detail is not UNSET:
            field_dict["bank_detail"] = bank_detail

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_return_order_body_franchisee_seller_documents_item import UpdateReturnOrderBodyFranchiseeSellerDocumentsItem # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        address_line_1 = d.pop("address_line_1", UNSET)

        address_line_2 = d.pop("address_line_2", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        country = d.pop("country", UNSET)

        pin_code = d.pop("pin_code", UNSET)

        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        _documents = d.pop("documents", UNSET)
        documents: list[UpdateReturnOrderBodyFranchiseeSellerDocumentsItem] | Unset = UNSET
        if _documents is not UNSET:
            documents = []
            for documents_item_data in _documents:
                documents_item = UpdateReturnOrderBodyFranchiseeSellerDocumentsItem.from_dict(documents_item_data)



                documents.append(documents_item)


        bank_detail = cast(list[str], d.pop("bank_detail", UNSET))


        update_return_order_body_franchisee_seller = cls(
            name=name,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            city=city,
            state=state,
            country=country,
            pin_code=pin_code,
            email=email,
            phone=phone,
            documents=documents,
            bank_detail=bank_detail,
        )


        update_return_order_body_franchisee_seller.additional_properties = d
        return update_return_order_body_franchisee_seller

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
