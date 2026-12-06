from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.check_serviceability_response_200_covid_zones import CheckServiceabilityResponse200CovidZones
  from ..models.check_serviceability_response_200_data_type_0 import CheckServiceabilityResponse200DataType0
  from ..models.check_serviceability_response_200_data_type_1_item import CheckServiceabilityResponse200DataType1Item





T = TypeVar("T", bound="CheckServiceabilityResponse200")



@_attrs_define
class CheckServiceabilityResponse200:
    """ 
        Attributes:
            status (int | Unset): Result status carried in the body; 200 on success, 404 when no courier is serviceable.
            message (str | Unset): Present when no courier is serviceable, e.g. 'No Courier Serviceable'.
            data (CheckServiceabilityResponse200DataType0 | list[CheckServiceabilityResponse200DataType1Item] | Unset):
                Serviceable couriers for the shipment: `available_courier_companies` plus the recommendation keys beside it. For
                hyperlocal and quick orders the API returns a list of courier entries instead. For hyperlocal (Shiprocket Quick)
                requests `data` is instead an array of one entry carrying `courier_name`, `rates`, `rto_rates`, `etd`,
                `etd_hours` and `distance`.
            currency (str | Unset):
            label_generate_type (int | Unset):
            is_latlong (int | Unset):
            seller_address (list[Any] | Unset):
            covid_zones (CheckServiceabilityResponse200CovidZones | Unset):
            dg_courier (int | Unset):
            is_allow_templatized_pricing (bool | Unset):
            is_zone_from_mongo (bool | Unset):
            is_old_zone_opted (bool | Unset):
            on_new_zone (int | Unset):
            eligible_for_insurance (bool | Unset):
            company_auto_shipment_insurance_setting (bool | Unset):
            insurance_opted_at_order_creation (Any | Unset):
            user_insurance_manadatory (bool | Unset):
     """

    status: int | Unset = UNSET
    message: str | Unset = UNSET
    data: CheckServiceabilityResponse200DataType0 | list[CheckServiceabilityResponse200DataType1Item] | Unset = UNSET
    currency: str | Unset = UNSET
    label_generate_type: int | Unset = UNSET
    is_latlong: int | Unset = UNSET
    seller_address: list[Any] | Unset = UNSET
    covid_zones: CheckServiceabilityResponse200CovidZones | Unset = UNSET
    dg_courier: int | Unset = UNSET
    is_allow_templatized_pricing: bool | Unset = UNSET
    is_zone_from_mongo: bool | Unset = UNSET
    is_old_zone_opted: bool | Unset = UNSET
    on_new_zone: int | Unset = UNSET
    eligible_for_insurance: bool | Unset = UNSET
    company_auto_shipment_insurance_setting: bool | Unset = UNSET
    insurance_opted_at_order_creation: Any | Unset = UNSET
    user_insurance_manadatory: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.check_serviceability_response_200_covid_zones import CheckServiceabilityResponse200CovidZones # noqa: PLC0415
        from ..models.check_serviceability_response_200_data_type_0 import CheckServiceabilityResponse200DataType0 # noqa: PLC0415
        from ..models.check_serviceability_response_200_data_type_1_item import CheckServiceabilityResponse200DataType1Item # noqa: PLC0415
        status = self.status

        message = self.message

        data: dict[str, Any] | list[dict[str, Any]] | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, CheckServiceabilityResponse200DataType0):
            data = self.data.to_dict()
        else:
            data = []
            for data_type_1_item_data in self.data:
                data_type_1_item = data_type_1_item_data.to_dict()
                data.append(data_type_1_item)




        currency = self.currency

        label_generate_type = self.label_generate_type

        is_latlong = self.is_latlong

        seller_address: list[Any] | Unset = UNSET
        if not isinstance(self.seller_address, Unset):
            seller_address = self.seller_address



        covid_zones: dict[str, Any] | Unset = UNSET
        if not isinstance(self.covid_zones, Unset):
            covid_zones = self.covid_zones.to_dict()

        dg_courier = self.dg_courier

        is_allow_templatized_pricing = self.is_allow_templatized_pricing

        is_zone_from_mongo = self.is_zone_from_mongo

        is_old_zone_opted = self.is_old_zone_opted

        on_new_zone = self.on_new_zone

        eligible_for_insurance = self.eligible_for_insurance

        company_auto_shipment_insurance_setting = self.company_auto_shipment_insurance_setting

        insurance_opted_at_order_creation = self.insurance_opted_at_order_creation

        user_insurance_manadatory = self.user_insurance_manadatory


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if message is not UNSET:
            field_dict["message"] = message
        if data is not UNSET:
            field_dict["data"] = data
        if currency is not UNSET:
            field_dict["currency"] = currency
        if label_generate_type is not UNSET:
            field_dict["label_generate_type"] = label_generate_type
        if is_latlong is not UNSET:
            field_dict["is_latlong"] = is_latlong
        if seller_address is not UNSET:
            field_dict["seller_address"] = seller_address
        if covid_zones is not UNSET:
            field_dict["covid_zones"] = covid_zones
        if dg_courier is not UNSET:
            field_dict["dg_courier"] = dg_courier
        if is_allow_templatized_pricing is not UNSET:
            field_dict["is_allow_templatized_pricing"] = is_allow_templatized_pricing
        if is_zone_from_mongo is not UNSET:
            field_dict["is_zone_from_mongo"] = is_zone_from_mongo
        if is_old_zone_opted is not UNSET:
            field_dict["is_old_zone_opted"] = is_old_zone_opted
        if on_new_zone is not UNSET:
            field_dict["on_new_zone"] = on_new_zone
        if eligible_for_insurance is not UNSET:
            field_dict["eligible_for_insurance"] = eligible_for_insurance
        if company_auto_shipment_insurance_setting is not UNSET:
            field_dict["company_auto_shipment_insurance_setting"] = company_auto_shipment_insurance_setting
        if insurance_opted_at_order_creation is not UNSET:
            field_dict["insurance_opted_at_order_creation"] = insurance_opted_at_order_creation
        if user_insurance_manadatory is not UNSET:
            field_dict["user_insurance_manadatory"] = user_insurance_manadatory

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.check_serviceability_response_200_covid_zones import CheckServiceabilityResponse200CovidZones # noqa: PLC0415
        from ..models.check_serviceability_response_200_data_type_0 import CheckServiceabilityResponse200DataType0 # noqa: PLC0415
        from ..models.check_serviceability_response_200_data_type_1_item import CheckServiceabilityResponse200DataType1Item # noqa: PLC0415
        d = dict(src_dict)
        status = d.pop("status", UNSET)

        message = d.pop("message", UNSET)

        def _parse_data(data: object) -> CheckServiceabilityResponse200DataType0 | list[CheckServiceabilityResponse200DataType1Item] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_0 = CheckServiceabilityResponse200DataType0.from_dict(data)



                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            data_type_1 = []
            _data_type_1 = data
            for data_type_1_item_data in (_data_type_1):
                data_type_1_item = CheckServiceabilityResponse200DataType1Item.from_dict(data_type_1_item_data)



                data_type_1.append(data_type_1_item)

            return data_type_1

        data = _parse_data(d.pop("data", UNSET))


        currency = d.pop("currency", UNSET)

        label_generate_type = d.pop("label_generate_type", UNSET)

        is_latlong = d.pop("is_latlong", UNSET)

        seller_address = cast(list[Any], d.pop("seller_address", UNSET))


        _covid_zones = d.pop("covid_zones", UNSET)
        covid_zones: CheckServiceabilityResponse200CovidZones | Unset
        if isinstance(_covid_zones,  Unset):
            covid_zones = UNSET
        else:
            covid_zones = CheckServiceabilityResponse200CovidZones.from_dict(_covid_zones)




        dg_courier = d.pop("dg_courier", UNSET)

        is_allow_templatized_pricing = d.pop("is_allow_templatized_pricing", UNSET)

        is_zone_from_mongo = d.pop("is_zone_from_mongo", UNSET)

        is_old_zone_opted = d.pop("is_old_zone_opted", UNSET)

        on_new_zone = d.pop("on_new_zone", UNSET)

        eligible_for_insurance = d.pop("eligible_for_insurance", UNSET)

        company_auto_shipment_insurance_setting = d.pop("company_auto_shipment_insurance_setting", UNSET)

        insurance_opted_at_order_creation = d.pop("insurance_opted_at_order_creation", UNSET)

        user_insurance_manadatory = d.pop("user_insurance_manadatory", UNSET)

        check_serviceability_response_200 = cls(
            status=status,
            message=message,
            data=data,
            currency=currency,
            label_generate_type=label_generate_type,
            is_latlong=is_latlong,
            seller_address=seller_address,
            covid_zones=covid_zones,
            dg_courier=dg_courier,
            is_allow_templatized_pricing=is_allow_templatized_pricing,
            is_zone_from_mongo=is_zone_from_mongo,
            is_old_zone_opted=is_old_zone_opted,
            on_new_zone=on_new_zone,
            eligible_for_insurance=eligible_for_insurance,
            company_auto_shipment_insurance_setting=company_auto_shipment_insurance_setting,
            insurance_opted_at_order_creation=insurance_opted_at_order_creation,
            user_insurance_manadatory=user_insurance_manadatory,
        )


        check_serviceability_response_200.additional_properties = d
        return check_serviceability_response_200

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
