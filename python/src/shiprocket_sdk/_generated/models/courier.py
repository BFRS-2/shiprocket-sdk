from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="Courier")



@_attrs_define
class Courier:
    """ 
        Attributes:
            courier_company_id (int | Unset): Courier company identifier.
            courier_name (str | Unset): Courier display name.
            rate (float | str | Unset): Total charge for this courier for the weight, dimensions and payment method you
                sent, from your account's rate card. The string `"N/A"` when no rate is found for this courier.
            etd (str | Unset):
            etd_hours (int | Unset):
            base_weight (str | Unset): Returned as a string on the live API.
            rank (str | Unset): Returned as a string on the live API.
            rto_charges (float | Unset): Return-to-origin (RTO) charge, debited only if the shipment comes back to you.
            is_hyperlocal (bool | Unset): Whether the courier is a hyperlocal courier.
            estimated_delivery_days (str | Unset):
            cod (int | Unset):
            cod_charges (int | Unset): COD charge part of `rate`. `0` when no rate is found.
            cod_multiplier (float | Unset):
            freight_charge (float | int | Unset): Shipping (freight) part of `rate`. `0` when no rate is found.
            is_custom_rate (int | Unset):
            min_weight (float | Unset):
            base_courier_id (Any | Unset):
            mode (int | Unset):
            is_surface (bool | Unset):
            is_international (int | Unset):
            rating (float | Unset):
            delivery_performance (float | int | Unset):
            pickup_performance (float | Unset):
            rto_performance (float | int | Unset):
            tracking_performance (float | int | Unset):
            weight_cases (float | Unset):
            suppress_text (str | Unset):
            suppress_date (str | Unset):
            suppression_dates (Any | Unset):
            pickup_supress_hours (int | Unset):
            seconds_left_for_pickup (int | Unset):
            cutoff_time (str | Unset):
            realtime_tracking (str | Unset):
            pod_available (str | Unset):
            call_before_delivery (str | Unset):
            delivery_boy_contact (str | Unset):
            courier_type (str | Unset):
            is_rto_address_available (bool | Unset):
            air_max_weight (str | Unset):
            surface_max_weight (str | Unset):
            odablock (bool | Unset):
            qc_courier (int | Unset):
            city (str | Unset):
            state (str | Unset):
            postcode (str | Unset):
            region (int | Unset):
            local_region (int | Unset):
            metro (int | Unset):
            coverage_charges (float | int | Unset): Coverage fee, when it applies.
            description (str | Unset):
            blocked (int | Unset):
            block_reason (Any | Unset):
            entry_tax (int | Unset):
            pickup_availability (str | Unset):
            cost (str | Unset):
            pickup_priority (str | Unset):
            other_charges (int | Unset): Other charges.
            charge_weight (float | Unset): The weight the rate was computed on. `0` when no rate is found.
     """

    courier_company_id: int | Unset = UNSET
    courier_name: str | Unset = UNSET
    rate: float | str | Unset = UNSET
    etd: str | Unset = UNSET
    etd_hours: int | Unset = UNSET
    base_weight: str | Unset = UNSET
    rank: str | Unset = UNSET
    rto_charges: float | Unset = UNSET
    is_hyperlocal: bool | Unset = UNSET
    estimated_delivery_days: str | Unset = UNSET
    cod: int | Unset = UNSET
    cod_charges: int | Unset = UNSET
    cod_multiplier: float | Unset = UNSET
    freight_charge: float | int | Unset = UNSET
    is_custom_rate: int | Unset = UNSET
    min_weight: float | Unset = UNSET
    base_courier_id: Any | Unset = UNSET
    mode: int | Unset = UNSET
    is_surface: bool | Unset = UNSET
    is_international: int | Unset = UNSET
    rating: float | Unset = UNSET
    delivery_performance: float | int | Unset = UNSET
    pickup_performance: float | Unset = UNSET
    rto_performance: float | int | Unset = UNSET
    tracking_performance: float | int | Unset = UNSET
    weight_cases: float | Unset = UNSET
    suppress_text: str | Unset = UNSET
    suppress_date: str | Unset = UNSET
    suppression_dates: Any | Unset = UNSET
    pickup_supress_hours: int | Unset = UNSET
    seconds_left_for_pickup: int | Unset = UNSET
    cutoff_time: str | Unset = UNSET
    realtime_tracking: str | Unset = UNSET
    pod_available: str | Unset = UNSET
    call_before_delivery: str | Unset = UNSET
    delivery_boy_contact: str | Unset = UNSET
    courier_type: str | Unset = UNSET
    is_rto_address_available: bool | Unset = UNSET
    air_max_weight: str | Unset = UNSET
    surface_max_weight: str | Unset = UNSET
    odablock: bool | Unset = UNSET
    qc_courier: int | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    postcode: str | Unset = UNSET
    region: int | Unset = UNSET
    local_region: int | Unset = UNSET
    metro: int | Unset = UNSET
    coverage_charges: float | int | Unset = UNSET
    description: str | Unset = UNSET
    blocked: int | Unset = UNSET
    block_reason: Any | Unset = UNSET
    entry_tax: int | Unset = UNSET
    pickup_availability: str | Unset = UNSET
    cost: str | Unset = UNSET
    pickup_priority: str | Unset = UNSET
    other_charges: int | Unset = UNSET
    charge_weight: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        courier_company_id = self.courier_company_id

        courier_name = self.courier_name

        rate: float | str | Unset
        if isinstance(self.rate, Unset):
            rate = UNSET
        else:
            rate = self.rate

        etd = self.etd

        etd_hours = self.etd_hours

        base_weight = self.base_weight

        rank = self.rank

        rto_charges = self.rto_charges

        is_hyperlocal = self.is_hyperlocal

        estimated_delivery_days = self.estimated_delivery_days

        cod = self.cod

        cod_charges = self.cod_charges

        cod_multiplier = self.cod_multiplier

        freight_charge: float | int | Unset
        if isinstance(self.freight_charge, Unset):
            freight_charge = UNSET
        else:
            freight_charge = self.freight_charge

        is_custom_rate = self.is_custom_rate

        min_weight = self.min_weight

        base_courier_id = self.base_courier_id

        mode = self.mode

        is_surface = self.is_surface

        is_international = self.is_international

        rating = self.rating

        delivery_performance: float | int | Unset
        if isinstance(self.delivery_performance, Unset):
            delivery_performance = UNSET
        else:
            delivery_performance = self.delivery_performance

        pickup_performance = self.pickup_performance

        rto_performance: float | int | Unset
        if isinstance(self.rto_performance, Unset):
            rto_performance = UNSET
        else:
            rto_performance = self.rto_performance

        tracking_performance: float | int | Unset
        if isinstance(self.tracking_performance, Unset):
            tracking_performance = UNSET
        else:
            tracking_performance = self.tracking_performance

        weight_cases = self.weight_cases

        suppress_text = self.suppress_text

        suppress_date = self.suppress_date

        suppression_dates = self.suppression_dates

        pickup_supress_hours = self.pickup_supress_hours

        seconds_left_for_pickup = self.seconds_left_for_pickup

        cutoff_time = self.cutoff_time

        realtime_tracking = self.realtime_tracking

        pod_available = self.pod_available

        call_before_delivery = self.call_before_delivery

        delivery_boy_contact = self.delivery_boy_contact

        courier_type = self.courier_type

        is_rto_address_available = self.is_rto_address_available

        air_max_weight = self.air_max_weight

        surface_max_weight = self.surface_max_weight

        odablock = self.odablock

        qc_courier = self.qc_courier

        city = self.city

        state = self.state

        postcode = self.postcode

        region = self.region

        local_region = self.local_region

        metro = self.metro

        coverage_charges: float | int | Unset
        if isinstance(self.coverage_charges, Unset):
            coverage_charges = UNSET
        else:
            coverage_charges = self.coverage_charges

        description = self.description

        blocked = self.blocked

        block_reason = self.block_reason

        entry_tax = self.entry_tax

        pickup_availability = self.pickup_availability

        cost = self.cost

        pickup_priority = self.pickup_priority

        other_charges = self.other_charges

        charge_weight = self.charge_weight


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if courier_company_id is not UNSET:
            field_dict["courier_company_id"] = courier_company_id
        if courier_name is not UNSET:
            field_dict["courier_name"] = courier_name
        if rate is not UNSET:
            field_dict["rate"] = rate
        if etd is not UNSET:
            field_dict["etd"] = etd
        if etd_hours is not UNSET:
            field_dict["etd_hours"] = etd_hours
        if base_weight is not UNSET:
            field_dict["base_weight"] = base_weight
        if rank is not UNSET:
            field_dict["rank"] = rank
        if rto_charges is not UNSET:
            field_dict["rto_charges"] = rto_charges
        if is_hyperlocal is not UNSET:
            field_dict["is_hyperlocal"] = is_hyperlocal
        if estimated_delivery_days is not UNSET:
            field_dict["estimated_delivery_days"] = estimated_delivery_days
        if cod is not UNSET:
            field_dict["cod"] = cod
        if cod_charges is not UNSET:
            field_dict["cod_charges"] = cod_charges
        if cod_multiplier is not UNSET:
            field_dict["cod_multiplier"] = cod_multiplier
        if freight_charge is not UNSET:
            field_dict["freight_charge"] = freight_charge
        if is_custom_rate is not UNSET:
            field_dict["is_custom_rate"] = is_custom_rate
        if min_weight is not UNSET:
            field_dict["min_weight"] = min_weight
        if base_courier_id is not UNSET:
            field_dict["base_courier_id"] = base_courier_id
        if mode is not UNSET:
            field_dict["mode"] = mode
        if is_surface is not UNSET:
            field_dict["is_surface"] = is_surface
        if is_international is not UNSET:
            field_dict["is_international"] = is_international
        if rating is not UNSET:
            field_dict["rating"] = rating
        if delivery_performance is not UNSET:
            field_dict["delivery_performance"] = delivery_performance
        if pickup_performance is not UNSET:
            field_dict["pickup_performance"] = pickup_performance
        if rto_performance is not UNSET:
            field_dict["rto_performance"] = rto_performance
        if tracking_performance is not UNSET:
            field_dict["tracking_performance"] = tracking_performance
        if weight_cases is not UNSET:
            field_dict["weight_cases"] = weight_cases
        if suppress_text is not UNSET:
            field_dict["suppress_text"] = suppress_text
        if suppress_date is not UNSET:
            field_dict["suppress_date"] = suppress_date
        if suppression_dates is not UNSET:
            field_dict["suppression_dates"] = suppression_dates
        if pickup_supress_hours is not UNSET:
            field_dict["pickup_supress_hours"] = pickup_supress_hours
        if seconds_left_for_pickup is not UNSET:
            field_dict["seconds_left_for_pickup"] = seconds_left_for_pickup
        if cutoff_time is not UNSET:
            field_dict["cutoff_time"] = cutoff_time
        if realtime_tracking is not UNSET:
            field_dict["realtime_tracking"] = realtime_tracking
        if pod_available is not UNSET:
            field_dict["pod_available"] = pod_available
        if call_before_delivery is not UNSET:
            field_dict["call_before_delivery"] = call_before_delivery
        if delivery_boy_contact is not UNSET:
            field_dict["delivery_boy_contact"] = delivery_boy_contact
        if courier_type is not UNSET:
            field_dict["courier_type"] = courier_type
        if is_rto_address_available is not UNSET:
            field_dict["is_rto_address_available"] = is_rto_address_available
        if air_max_weight is not UNSET:
            field_dict["air_max_weight"] = air_max_weight
        if surface_max_weight is not UNSET:
            field_dict["surface_max_weight"] = surface_max_weight
        if odablock is not UNSET:
            field_dict["odablock"] = odablock
        if qc_courier is not UNSET:
            field_dict["qc_courier"] = qc_courier
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if region is not UNSET:
            field_dict["region"] = region
        if local_region is not UNSET:
            field_dict["local_region"] = local_region
        if metro is not UNSET:
            field_dict["metro"] = metro
        if coverage_charges is not UNSET:
            field_dict["coverage_charges"] = coverage_charges
        if description is not UNSET:
            field_dict["description"] = description
        if blocked is not UNSET:
            field_dict["blocked"] = blocked
        if block_reason is not UNSET:
            field_dict["block_reason"] = block_reason
        if entry_tax is not UNSET:
            field_dict["entry_tax"] = entry_tax
        if pickup_availability is not UNSET:
            field_dict["pickup_availability"] = pickup_availability
        if cost is not UNSET:
            field_dict["cost"] = cost
        if pickup_priority is not UNSET:
            field_dict["pickup_priority"] = pickup_priority
        if other_charges is not UNSET:
            field_dict["other_charges"] = other_charges
        if charge_weight is not UNSET:
            field_dict["charge_weight"] = charge_weight

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        courier_company_id = d.pop("courier_company_id", UNSET)

        courier_name = d.pop("courier_name", UNSET)

        def _parse_rate(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        rate = _parse_rate(d.pop("rate", UNSET))


        etd = d.pop("etd", UNSET)

        etd_hours = d.pop("etd_hours", UNSET)

        base_weight = d.pop("base_weight", UNSET)

        rank = d.pop("rank", UNSET)

        rto_charges = d.pop("rto_charges", UNSET)

        is_hyperlocal = d.pop("is_hyperlocal", UNSET)

        estimated_delivery_days = d.pop("estimated_delivery_days", UNSET)

        cod = d.pop("cod", UNSET)

        cod_charges = d.pop("cod_charges", UNSET)

        cod_multiplier = d.pop("cod_multiplier", UNSET)

        def _parse_freight_charge(data: object) -> float | int | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | int | Unset, data)

        freight_charge = _parse_freight_charge(d.pop("freight_charge", UNSET))


        is_custom_rate = d.pop("is_custom_rate", UNSET)

        min_weight = d.pop("min_weight", UNSET)

        base_courier_id = d.pop("base_courier_id", UNSET)

        mode = d.pop("mode", UNSET)

        is_surface = d.pop("is_surface", UNSET)

        is_international = d.pop("is_international", UNSET)

        rating = d.pop("rating", UNSET)

        def _parse_delivery_performance(data: object) -> float | int | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | int | Unset, data)

        delivery_performance = _parse_delivery_performance(d.pop("delivery_performance", UNSET))


        pickup_performance = d.pop("pickup_performance", UNSET)

        def _parse_rto_performance(data: object) -> float | int | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | int | Unset, data)

        rto_performance = _parse_rto_performance(d.pop("rto_performance", UNSET))


        def _parse_tracking_performance(data: object) -> float | int | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | int | Unset, data)

        tracking_performance = _parse_tracking_performance(d.pop("tracking_performance", UNSET))


        weight_cases = d.pop("weight_cases", UNSET)

        suppress_text = d.pop("suppress_text", UNSET)

        suppress_date = d.pop("suppress_date", UNSET)

        suppression_dates = d.pop("suppression_dates", UNSET)

        pickup_supress_hours = d.pop("pickup_supress_hours", UNSET)

        seconds_left_for_pickup = d.pop("seconds_left_for_pickup", UNSET)

        cutoff_time = d.pop("cutoff_time", UNSET)

        realtime_tracking = d.pop("realtime_tracking", UNSET)

        pod_available = d.pop("pod_available", UNSET)

        call_before_delivery = d.pop("call_before_delivery", UNSET)

        delivery_boy_contact = d.pop("delivery_boy_contact", UNSET)

        courier_type = d.pop("courier_type", UNSET)

        is_rto_address_available = d.pop("is_rto_address_available", UNSET)

        air_max_weight = d.pop("air_max_weight", UNSET)

        surface_max_weight = d.pop("surface_max_weight", UNSET)

        odablock = d.pop("odablock", UNSET)

        qc_courier = d.pop("qc_courier", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        postcode = d.pop("postcode", UNSET)

        region = d.pop("region", UNSET)

        local_region = d.pop("local_region", UNSET)

        metro = d.pop("metro", UNSET)

        def _parse_coverage_charges(data: object) -> float | int | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | int | Unset, data)

        coverage_charges = _parse_coverage_charges(d.pop("coverage_charges", UNSET))


        description = d.pop("description", UNSET)

        blocked = d.pop("blocked", UNSET)

        block_reason = d.pop("block_reason", UNSET)

        entry_tax = d.pop("entry_tax", UNSET)

        pickup_availability = d.pop("pickup_availability", UNSET)

        cost = d.pop("cost", UNSET)

        pickup_priority = d.pop("pickup_priority", UNSET)

        other_charges = d.pop("other_charges", UNSET)

        charge_weight = d.pop("charge_weight", UNSET)

        courier = cls(
            courier_company_id=courier_company_id,
            courier_name=courier_name,
            rate=rate,
            etd=etd,
            etd_hours=etd_hours,
            base_weight=base_weight,
            rank=rank,
            rto_charges=rto_charges,
            is_hyperlocal=is_hyperlocal,
            estimated_delivery_days=estimated_delivery_days,
            cod=cod,
            cod_charges=cod_charges,
            cod_multiplier=cod_multiplier,
            freight_charge=freight_charge,
            is_custom_rate=is_custom_rate,
            min_weight=min_weight,
            base_courier_id=base_courier_id,
            mode=mode,
            is_surface=is_surface,
            is_international=is_international,
            rating=rating,
            delivery_performance=delivery_performance,
            pickup_performance=pickup_performance,
            rto_performance=rto_performance,
            tracking_performance=tracking_performance,
            weight_cases=weight_cases,
            suppress_text=suppress_text,
            suppress_date=suppress_date,
            suppression_dates=suppression_dates,
            pickup_supress_hours=pickup_supress_hours,
            seconds_left_for_pickup=seconds_left_for_pickup,
            cutoff_time=cutoff_time,
            realtime_tracking=realtime_tracking,
            pod_available=pod_available,
            call_before_delivery=call_before_delivery,
            delivery_boy_contact=delivery_boy_contact,
            courier_type=courier_type,
            is_rto_address_available=is_rto_address_available,
            air_max_weight=air_max_weight,
            surface_max_weight=surface_max_weight,
            odablock=odablock,
            qc_courier=qc_courier,
            city=city,
            state=state,
            postcode=postcode,
            region=region,
            local_region=local_region,
            metro=metro,
            coverage_charges=coverage_charges,
            description=description,
            blocked=blocked,
            block_reason=block_reason,
            entry_tax=entry_tax,
            pickup_availability=pickup_availability,
            cost=cost,
            pickup_priority=pickup_priority,
            other_charges=other_charges,
            charge_weight=charge_weight,
        )


        courier.additional_properties = d
        return courier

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
