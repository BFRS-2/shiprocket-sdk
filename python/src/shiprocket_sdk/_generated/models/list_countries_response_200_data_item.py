from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.list_countries_response_200_data_item_validation_type_0 import ListCountriesResponse200DataItemValidationType0





T = TypeVar("T", bound="ListCountriesResponse200DataItem")



@_attrs_define
class ListCountriesResponse200DataItem:
    """ 
        Attributes:
            id (int): Country id (int unsigned, primary key).
            name (str): Country name (varchar 255, not null).
            iso_code_2 (str): ISO 3166-1 alpha-2 code (varchar 2, not null).
            iso_code_3 (str): ISO 3166-1 alpha-3 code (varchar 3, not null).
            isd_code (str): International dialling code (varchar 10, not null).
            address_format (str): Address format template for the country (text, not null; often empty string).
            postcode_required (int): 1 when an address in this country needs a postcode, 0 when it does not.
            status (int): Active flag for the country (tinyint, not null).
            validation (list[str] | ListCountriesResponse200DataItemValidationType0 | None):
            country_flag (None | str): SVG flag filename (e.g. 'in.svg') resolved from config srx.countries_flag by upper-
                cased iso_code_2; null when iso_code_2 is empty or no mapping exists. This is a filename, not a URL.
     """

    id: int
    name: str
    iso_code_2: str
    iso_code_3: str
    isd_code: str
    address_format: str
    postcode_required: int
    status: int
    validation: list[str] | ListCountriesResponse200DataItemValidationType0 | None
    country_flag: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_countries_response_200_data_item_validation_type_0 import ListCountriesResponse200DataItemValidationType0 # noqa: PLC0415
        id = self.id

        name = self.name

        iso_code_2 = self.iso_code_2

        iso_code_3 = self.iso_code_3

        isd_code = self.isd_code

        address_format = self.address_format

        postcode_required = self.postcode_required

        status = self.status

        validation: dict[str, Any] | list[str] | None
        if isinstance(self.validation, ListCountriesResponse200DataItemValidationType0):
            validation = self.validation.to_dict()
        elif isinstance(self.validation, list):
            validation = self.validation


        else:
            validation = self.validation

        country_flag: None | str
        country_flag = self.country_flag


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "iso_code_2": iso_code_2,
            "iso_code_3": iso_code_3,
            "isd_code": isd_code,
            "address_format": address_format,
            "postcode_required": postcode_required,
            "status": status,
            "validation": validation,
            "country_flag": country_flag,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_countries_response_200_data_item_validation_type_0 import ListCountriesResponse200DataItemValidationType0 # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        iso_code_2 = d.pop("iso_code_2")

        iso_code_3 = d.pop("iso_code_3")

        isd_code = d.pop("isd_code")

        address_format = d.pop("address_format")

        postcode_required = d.pop("postcode_required")

        status = d.pop("status")

        def _parse_validation(data: object) -> list[str] | ListCountriesResponse200DataItemValidationType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                validation_type_0 = ListCountriesResponse200DataItemValidationType0.from_dict(data)



                return validation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                validation_type_1 = cast(list[str], data)

                return validation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | ListCountriesResponse200DataItemValidationType0 | None, data)

        validation = _parse_validation(d.pop("validation"))


        def _parse_country_flag(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        country_flag = _parse_country_flag(d.pop("country_flag"))


        list_countries_response_200_data_item = cls(
            id=id,
            name=name,
            iso_code_2=iso_code_2,
            iso_code_3=iso_code_3,
            isd_code=isd_code,
            address_format=address_format,
            postcode_required=postcode_required,
            status=status,
            validation=validation,
            country_flag=country_flag,
        )


        list_countries_response_200_data_item.additional_properties = d
        return list_countries_response_200_data_item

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
