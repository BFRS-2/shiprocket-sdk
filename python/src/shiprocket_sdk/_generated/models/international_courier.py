from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.international_courier_rate import InternationalCourierRate





T = TypeVar("T", bound="InternationalCourier")



@_attrs_define
class InternationalCourier:
    """ 
        Attributes:
            courier_company_id (int | Unset):
            courier_name (str | Unset):
            mode (str | Unset):
            min_weight (float | Unset):
            charge_weight (float | Unset):
            is_international (int | Unset):
            rating (float | Unset):
            blocked (int | Unset):
            service_type (None | str | Unset):
            etd (str | Unset):
            estimated_delivery_days (str | Unset):
            etd_hours (float | Unset):
            rate (InternationalCourierRate | Unset): Courier rate block including the rate, additional details and any
                IOSS/EORI/VAT/surcharge adjustments.
            base_courier_id (int | None | Unset):
            courier_url (str | Unset):
            sla_days (int | Unset):
            extra_charges_total (float | Unset):
            ioss_fee (float | Unset):
            eori_fee (float | Unset):
            international_vat_amount (float | Unset):
     """

    courier_company_id: int | Unset = UNSET
    courier_name: str | Unset = UNSET
    mode: str | Unset = UNSET
    min_weight: float | Unset = UNSET
    charge_weight: float | Unset = UNSET
    is_international: int | Unset = UNSET
    rating: float | Unset = UNSET
    blocked: int | Unset = UNSET
    service_type: None | str | Unset = UNSET
    etd: str | Unset = UNSET
    estimated_delivery_days: str | Unset = UNSET
    etd_hours: float | Unset = UNSET
    rate: InternationalCourierRate | Unset = UNSET
    base_courier_id: int | None | Unset = UNSET
    courier_url: str | Unset = UNSET
    sla_days: int | Unset = UNSET
    extra_charges_total: float | Unset = UNSET
    ioss_fee: float | Unset = UNSET
    eori_fee: float | Unset = UNSET
    international_vat_amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.international_courier_rate import InternationalCourierRate # noqa: PLC0415
        courier_company_id = self.courier_company_id

        courier_name = self.courier_name

        mode = self.mode

        min_weight = self.min_weight

        charge_weight = self.charge_weight

        is_international = self.is_international

        rating = self.rating

        blocked = self.blocked

        service_type: None | str | Unset
        if isinstance(self.service_type, Unset):
            service_type = UNSET
        else:
            service_type = self.service_type

        etd = self.etd

        estimated_delivery_days = self.estimated_delivery_days

        etd_hours = self.etd_hours

        rate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rate, Unset):
            rate = self.rate.to_dict()

        base_courier_id: int | None | Unset
        if isinstance(self.base_courier_id, Unset):
            base_courier_id = UNSET
        else:
            base_courier_id = self.base_courier_id

        courier_url = self.courier_url

        sla_days = self.sla_days

        extra_charges_total = self.extra_charges_total

        ioss_fee = self.ioss_fee

        eori_fee = self.eori_fee

        international_vat_amount = self.international_vat_amount


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if mode is not UNSET:
            field_dict["mode"] = mode
        if min_weight is not UNSET:
            field_dict["min_weight"] = min_weight
        if charge_weight is not UNSET:
            field_dict["charge_weight"] = charge_weight
        if is_international is not UNSET:
            field_dict["is_international"] = is_international
        if rating is not UNSET:
            field_dict["rating"] = rating
        if blocked is not UNSET:
            field_dict["blocked"] = blocked
        if service_type is not UNSET:
            field_dict["service_type"] = service_type
        if etd is not UNSET:
            field_dict["etd"] = etd
        if estimated_delivery_days is not UNSET:
            field_dict["estimated_delivery_days"] = estimated_delivery_days
        if etd_hours is not UNSET:
            field_dict["etd_hours"] = etd_hours
        if rate is not UNSET:
            field_dict["rate"] = rate
        if base_courier_id is not UNSET:
            field_dict["base_courier_id"] = base_courier_id
        if courier_url is not UNSET:
            field_dict["courier_url"] = courier_url
        if sla_days is not UNSET:
            field_dict["sla_days"] = sla_days
        if extra_charges_total is not UNSET:
            field_dict["extra_charges_total"] = extra_charges_total
        if ioss_fee is not UNSET:
            field_dict["ioss_fee"] = ioss_fee
        if eori_fee is not UNSET:
            field_dict["eori_fee"] = eori_fee
        if international_vat_amount is not UNSET:
            field_dict["international_vat_amount"] = international_vat_amount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.international_courier_rate import InternationalCourierRate # noqa: PLC0415
        d = dict(src_dict)
        courier_company_id = d.pop("courier_company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        mode = d.pop("mode", UNSET)

        min_weight = d.pop("min_weight", UNSET)

        charge_weight = d.pop("charge_weight", UNSET)

        is_international = d.pop("is_international", UNSET)

        rating = d.pop("rating", UNSET)

        blocked = d.pop("blocked", UNSET)

        def _parse_service_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_type = _parse_service_type(d.pop("service_type", UNSET))


        etd = d.pop("etd", UNSET)

        estimated_delivery_days = d.pop("estimated_delivery_days", UNSET)

        etd_hours = d.pop("etd_hours", UNSET)

        _rate = d.pop("rate", UNSET)
        rate: InternationalCourierRate | Unset
        if isinstance(_rate,  Unset):
            rate = UNSET
        else:
            rate = InternationalCourierRate.from_dict(_rate)




        def _parse_base_courier_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        base_courier_id = _parse_base_courier_id(d.pop("base_courier_id", UNSET))


        courier_url = d.pop("courier_url", UNSET)

        sla_days = d.pop("sla_days", UNSET)

        extra_charges_total = d.pop("extra_charges_total", UNSET)

        ioss_fee = d.pop("ioss_fee", UNSET)

        eori_fee = d.pop("eori_fee", UNSET)

        international_vat_amount = d.pop("international_vat_amount", UNSET)

        international_courier = cls(
            courier_company_id=courier_company_id,
            courier_name=courier_name,
            mode=mode,
            min_weight=min_weight,
            charge_weight=charge_weight,
            is_international=is_international,
            rating=rating,
            blocked=blocked,
            service_type=service_type,
            etd=etd,
            estimated_delivery_days=estimated_delivery_days,
            etd_hours=etd_hours,
            rate=rate,
            base_courier_id=base_courier_id,
            courier_url=courier_url,
            sla_days=sla_days,
            extra_charges_total=extra_charges_total,
            ioss_fee=ioss_fee,
            eori_fee=eori_fee,
            international_vat_amount=international_vat_amount,
        )


        international_courier.additional_properties = d
        return international_courier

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
