from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.check_serviceability_response_200_data_type_0_recommended_by import CheckServiceabilityResponse200DataType0RecommendedBy
  from ..models.courier import Courier





T = TypeVar("T", bound="CheckServiceabilityResponse200DataType0")



@_attrs_define
class CheckServiceabilityResponse200DataType0:
    """ Serviceable couriers for the shipment: `available_courier_companies` plus the recommendation keys beside it. For
    hyperlocal and quick orders the API returns a list of courier entries instead. For hyperlocal (Shiprocket Quick)
    requests `data` is instead an array of one entry carrying `courier_name`, `rates`, `rto_rates`, `etd`, `etd_hours`
    and `distance`.

        Attributes:
            available_courier_companies (list[Courier] | Unset):
            child_courier_id (Any | Unset):
            is_recommendation_enabled (int | Unset):
            recommended_by (CheckServiceabilityResponse200DataType0RecommendedBy | Unset):
            recommended_courier_company_id (int | Unset):
            shiprocket_recommended_courier_id (int | Unset):
     """

    available_courier_companies: list[Courier] | Unset = UNSET
    child_courier_id: Any | Unset = UNSET
    is_recommendation_enabled: int | Unset = UNSET
    recommended_by: CheckServiceabilityResponse200DataType0RecommendedBy | Unset = UNSET
    recommended_courier_company_id: int | Unset = UNSET
    shiprocket_recommended_courier_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.check_serviceability_response_200_data_type_0_recommended_by import CheckServiceabilityResponse200DataType0RecommendedBy # noqa: PLC0415
        from ..models.courier import Courier # noqa: PLC0415
        available_courier_companies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.available_courier_companies, Unset):
            available_courier_companies = []
            for available_courier_companies_item_data in self.available_courier_companies:
                available_courier_companies_item = available_courier_companies_item_data.to_dict()
                available_courier_companies.append(available_courier_companies_item)



        child_courier_id = self.child_courier_id

        is_recommendation_enabled = self.is_recommendation_enabled

        recommended_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recommended_by, Unset):
            recommended_by = self.recommended_by.to_dict()

        recommended_courier_company_id = self.recommended_courier_company_id

        shiprocket_recommended_courier_id = self.shiprocket_recommended_courier_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if available_courier_companies is not UNSET:
            field_dict["available_courier_companies"] = available_courier_companies
        if child_courier_id is not UNSET:
            field_dict["child_courier_id"] = child_courier_id
        if is_recommendation_enabled is not UNSET:
            field_dict["is_recommendation_enabled"] = is_recommendation_enabled
        if recommended_by is not UNSET:
            field_dict["recommended_by"] = recommended_by
        if recommended_courier_company_id is not UNSET:
            field_dict["recommended_courier_company_id"] = recommended_courier_company_id
        if shiprocket_recommended_courier_id is not UNSET:
            field_dict["shiprocket_recommended_courier_id"] = shiprocket_recommended_courier_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.check_serviceability_response_200_data_type_0_recommended_by import CheckServiceabilityResponse200DataType0RecommendedBy # noqa: PLC0415
        from ..models.courier import Courier # noqa: PLC0415
        d = dict(src_dict)
        _available_courier_companies = d.pop("available_courier_companies", UNSET)
        available_courier_companies: list[Courier] | Unset = UNSET
        if _available_courier_companies is not UNSET:
            available_courier_companies = []
            for available_courier_companies_item_data in _available_courier_companies:
                available_courier_companies_item = Courier.from_dict(available_courier_companies_item_data)



                available_courier_companies.append(available_courier_companies_item)


        child_courier_id = d.pop("child_courier_id", UNSET)

        is_recommendation_enabled = d.pop("is_recommendation_enabled", UNSET)

        _recommended_by = d.pop("recommended_by", UNSET)
        recommended_by: CheckServiceabilityResponse200DataType0RecommendedBy | Unset
        if isinstance(_recommended_by,  Unset):
            recommended_by = UNSET
        else:
            recommended_by = CheckServiceabilityResponse200DataType0RecommendedBy.from_dict(_recommended_by)




        recommended_courier_company_id = d.pop("recommended_courier_company_id", UNSET)

        shiprocket_recommended_courier_id = d.pop("shiprocket_recommended_courier_id", UNSET)

        check_serviceability_response_200_data_type_0 = cls(
            available_courier_companies=available_courier_companies,
            child_courier_id=child_courier_id,
            is_recommendation_enabled=is_recommendation_enabled,
            recommended_by=recommended_by,
            recommended_courier_company_id=recommended_courier_company_id,
            shiprocket_recommended_courier_id=shiprocket_recommended_courier_id,
        )


        check_serviceability_response_200_data_type_0.additional_properties = d
        return check_serviceability_response_200_data_type_0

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
