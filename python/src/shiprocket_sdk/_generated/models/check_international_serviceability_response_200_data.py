from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.check_international_serviceability_response_200_data_recommendation_advance_rule_type_0 import CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0
  from ..models.check_international_serviceability_response_200_data_recommended_by import CheckInternationalServiceabilityResponse200DataRecommendedBy
  from ..models.international_courier import InternationalCourier





T = TypeVar("T", bound="CheckInternationalServiceabilityResponse200Data")



@_attrs_define
class CheckInternationalServiceabilityResponse200Data:
    """ 
        Attributes:
            is_recommendation_enabled (bool | Unset): Whether courier recommendation is enabled on your account.
            recommended_by (CheckInternationalServiceabilityResponse200DataRecommendedBy | Unset): Recommendation source,
                shaped as {id:int, title:string}.
            child_courier_id (int | None | Unset): Recommended courier's own id when it maps to a base courier, otherwise
                null.
            recommended_courier_company_id (int | Unset): base_courier_id when > 0, else the recommended courier_company_id;
                null when no courier is available.
            shiprocket_recommended_courier_id (int | Unset): Shiprocket's own recommended courier id.
            recommendation_advance_rule (CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0 |
                None | Unset): Advance recommendation rule applied, or null.
            available_courier_companies (list[InternationalCourier] | Unset):
            company_auto_shipment_insurance_setting (bool | Unset): Order_id path only.
            eligible_for_insurance (bool | Unset): Order_id path only.
            insurace_opted_at_order_creation (bool | Unset):
            user_insurance_manadatory (bool | Unset):
            extra_charged_allowed (bool | Unset): Order_id path only.
            international_status (str | Unset):
            eligible_for_heavy_insurance (bool | Unset): Order_id path only; true when a CargoX courier is offered.
     """

    is_recommendation_enabled: bool | Unset = UNSET
    recommended_by: CheckInternationalServiceabilityResponse200DataRecommendedBy | Unset = UNSET
    child_courier_id: int | None | Unset = UNSET
    recommended_courier_company_id: int | Unset = UNSET
    shiprocket_recommended_courier_id: int | Unset = UNSET
    recommendation_advance_rule: CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0 | None | Unset = UNSET
    available_courier_companies: list[InternationalCourier] | Unset = UNSET
    company_auto_shipment_insurance_setting: bool | Unset = UNSET
    eligible_for_insurance: bool | Unset = UNSET
    insurace_opted_at_order_creation: bool | Unset = UNSET
    user_insurance_manadatory: bool | Unset = UNSET
    extra_charged_allowed: bool | Unset = UNSET
    international_status: str | Unset = UNSET
    eligible_for_heavy_insurance: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.check_international_serviceability_response_200_data_recommendation_advance_rule_type_0 import CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0 # noqa: PLC0415
        from ..models.check_international_serviceability_response_200_data_recommended_by import CheckInternationalServiceabilityResponse200DataRecommendedBy # noqa: PLC0415
        from ..models.international_courier import InternationalCourier # noqa: PLC0415
        is_recommendation_enabled = self.is_recommendation_enabled

        recommended_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recommended_by, Unset):
            recommended_by = self.recommended_by.to_dict()

        child_courier_id: int | None | Unset
        if isinstance(self.child_courier_id, Unset):
            child_courier_id = UNSET
        else:
            child_courier_id = self.child_courier_id

        recommended_courier_company_id = self.recommended_courier_company_id

        shiprocket_recommended_courier_id = self.shiprocket_recommended_courier_id

        recommendation_advance_rule: dict[str, Any] | None | Unset
        if isinstance(self.recommendation_advance_rule, Unset):
            recommendation_advance_rule = UNSET
        elif isinstance(self.recommendation_advance_rule, CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0):
            recommendation_advance_rule = self.recommendation_advance_rule.to_dict()
        else:
            recommendation_advance_rule = self.recommendation_advance_rule

        available_courier_companies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.available_courier_companies, Unset):
            available_courier_companies = []
            for available_courier_companies_item_data in self.available_courier_companies:
                available_courier_companies_item = available_courier_companies_item_data.to_dict()
                available_courier_companies.append(available_courier_companies_item)



        company_auto_shipment_insurance_setting = self.company_auto_shipment_insurance_setting

        eligible_for_insurance = self.eligible_for_insurance

        insurace_opted_at_order_creation = self.insurace_opted_at_order_creation

        user_insurance_manadatory = self.user_insurance_manadatory

        extra_charged_allowed = self.extra_charged_allowed

        international_status = self.international_status

        eligible_for_heavy_insurance = self.eligible_for_heavy_insurance


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if is_recommendation_enabled is not UNSET:
            field_dict["is_recommendation_enabled"] = is_recommendation_enabled
        if recommended_by is not UNSET:
            field_dict["recommended_by"] = recommended_by
        if child_courier_id is not UNSET:
            field_dict["child_courier_id"] = child_courier_id
        if recommended_courier_company_id is not UNSET:
            field_dict["recommended_courier_company_id"] = recommended_courier_company_id
        if shiprocket_recommended_courier_id is not UNSET:
            field_dict["shiprocket_recommended_courier_id"] = shiprocket_recommended_courier_id
        if recommendation_advance_rule is not UNSET:
            field_dict["recommendation_advance_rule"] = recommendation_advance_rule
        if available_courier_companies is not UNSET:
            field_dict["available_courier_companies"] = available_courier_companies
        if company_auto_shipment_insurance_setting is not UNSET:
            field_dict["company_auto_shipment_insurance_setting"] = company_auto_shipment_insurance_setting
        if eligible_for_insurance is not UNSET:
            field_dict["eligible_for_insurance"] = eligible_for_insurance
        if insurace_opted_at_order_creation is not UNSET:
            field_dict["insurace_opted_at_order_creation"] = insurace_opted_at_order_creation
        if user_insurance_manadatory is not UNSET:
            field_dict["user_insurance_manadatory"] = user_insurance_manadatory
        if extra_charged_allowed is not UNSET:
            field_dict["extra_charged_allowed"] = extra_charged_allowed
        if international_status is not UNSET:
            field_dict["international_status"] = international_status
        if eligible_for_heavy_insurance is not UNSET:
            field_dict["eligible_for_heavy_insurance"] = eligible_for_heavy_insurance

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.check_international_serviceability_response_200_data_recommendation_advance_rule_type_0 import CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0 # noqa: PLC0415
        from ..models.check_international_serviceability_response_200_data_recommended_by import CheckInternationalServiceabilityResponse200DataRecommendedBy # noqa: PLC0415
        from ..models.international_courier import InternationalCourier # noqa: PLC0415
        d = dict(src_dict)
        is_recommendation_enabled = d.pop("is_recommendation_enabled", UNSET)

        _recommended_by = d.pop("recommended_by", UNSET)
        recommended_by: CheckInternationalServiceabilityResponse200DataRecommendedBy | Unset
        if isinstance(_recommended_by,  Unset):
            recommended_by = UNSET
        else:
            recommended_by = CheckInternationalServiceabilityResponse200DataRecommendedBy.from_dict(_recommended_by)




        def _parse_child_courier_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        child_courier_id = _parse_child_courier_id(d.pop("child_courier_id", UNSET))


        recommended_courier_company_id = d.pop("recommended_courier_company_id", UNSET)

        shiprocket_recommended_courier_id = d.pop("shiprocket_recommended_courier_id", UNSET)

        def _parse_recommendation_advance_rule(data: object) -> CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recommendation_advance_rule_type_0 = CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0.from_dict(data)



                return recommendation_advance_rule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckInternationalServiceabilityResponse200DataRecommendationAdvanceRuleType0 | None | Unset, data)

        recommendation_advance_rule = _parse_recommendation_advance_rule(d.pop("recommendation_advance_rule", UNSET))


        _available_courier_companies = d.pop("available_courier_companies", UNSET)
        available_courier_companies: list[InternationalCourier] | Unset = UNSET
        if _available_courier_companies is not UNSET:
            available_courier_companies = []
            for available_courier_companies_item_data in _available_courier_companies:
                available_courier_companies_item = InternationalCourier.from_dict(available_courier_companies_item_data)



                available_courier_companies.append(available_courier_companies_item)


        company_auto_shipment_insurance_setting = d.pop("company_auto_shipment_insurance_setting", UNSET)

        eligible_for_insurance = d.pop("eligible_for_insurance", UNSET)

        insurace_opted_at_order_creation = d.pop("insurace_opted_at_order_creation", UNSET)

        user_insurance_manadatory = d.pop("user_insurance_manadatory", UNSET)

        extra_charged_allowed = d.pop("extra_charged_allowed", UNSET)

        international_status = d.pop("international_status", UNSET)

        eligible_for_heavy_insurance = d.pop("eligible_for_heavy_insurance", UNSET)

        check_international_serviceability_response_200_data = cls(
            is_recommendation_enabled=is_recommendation_enabled,
            recommended_by=recommended_by,
            child_courier_id=child_courier_id,
            recommended_courier_company_id=recommended_courier_company_id,
            shiprocket_recommended_courier_id=shiprocket_recommended_courier_id,
            recommendation_advance_rule=recommendation_advance_rule,
            available_courier_companies=available_courier_companies,
            company_auto_shipment_insurance_setting=company_auto_shipment_insurance_setting,
            eligible_for_insurance=eligible_for_insurance,
            insurace_opted_at_order_creation=insurace_opted_at_order_creation,
            user_insurance_manadatory=user_insurance_manadatory,
            extra_charged_allowed=extra_charged_allowed,
            international_status=international_status,
            eligible_for_heavy_insurance=eligible_for_heavy_insurance,
        )


        check_international_serviceability_response_200_data.additional_properties = d
        return check_international_serviceability_response_200_data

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
