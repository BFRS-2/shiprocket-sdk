from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_couriers_response_200_courier_data_item import ListCouriersResponse200CourierDataItem





T = TypeVar("T", bound="ListCouriersResponse200")



@_attrs_define
class ListCouriersResponse200:
    """ 
        Attributes:
            total_courier_count (int | Unset): Count of active global couriers available to the company (plus own-key
                couriers when allowed).
            serviceable_pincodes_count (int | Unset): Distinct delivery-serviceable pincodes across the listed couriers
                (cached 24h).
            pickup_pincodes_count (int | Unset): Distinct pickup-serviceable pincodes across the listed couriers (cached
                24h).
            total_rto_count (int | Unset): Distinct RTO unfriendly pincodes across the listed couriers.
            total_oda_count (int | Unset): Distinct ODA unfriendly pincodes across the listed couriers.
            courier_data (list[ListCouriersResponse200CourierDataItem] | Unset): Couriers sorted by activated_date
                descending.
     """

    total_courier_count: int | Unset = UNSET
    serviceable_pincodes_count: int | Unset = UNSET
    pickup_pincodes_count: int | Unset = UNSET
    total_rto_count: int | Unset = UNSET
    total_oda_count: int | Unset = UNSET
    courier_data: list[ListCouriersResponse200CourierDataItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_couriers_response_200_courier_data_item import ListCouriersResponse200CourierDataItem # noqa: PLC0415
        total_courier_count = self.total_courier_count

        serviceable_pincodes_count = self.serviceable_pincodes_count

        pickup_pincodes_count = self.pickup_pincodes_count

        total_rto_count = self.total_rto_count

        total_oda_count = self.total_oda_count

        courier_data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.courier_data, Unset):
            courier_data = []
            for courier_data_item_data in self.courier_data:
                courier_data_item = courier_data_item_data.to_dict()
                courier_data.append(courier_data_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if total_courier_count is not UNSET:
            field_dict["total_courier_count"] = total_courier_count
        if serviceable_pincodes_count is not UNSET:
            field_dict["serviceable_pincodes_count"] = serviceable_pincodes_count
        if pickup_pincodes_count is not UNSET:
            field_dict["pickup_pincodes_count"] = pickup_pincodes_count
        if total_rto_count is not UNSET:
            field_dict["total_rto_count"] = total_rto_count
        if total_oda_count is not UNSET:
            field_dict["total_oda_count"] = total_oda_count
        if courier_data is not UNSET:
            field_dict["courier_data"] = courier_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_couriers_response_200_courier_data_item import ListCouriersResponse200CourierDataItem # noqa: PLC0415
        d = dict(src_dict)
        total_courier_count = d.pop("total_courier_count", UNSET)

        serviceable_pincodes_count = d.pop("serviceable_pincodes_count", UNSET)

        pickup_pincodes_count = d.pop("pickup_pincodes_count", UNSET)

        total_rto_count = d.pop("total_rto_count", UNSET)

        total_oda_count = d.pop("total_oda_count", UNSET)

        _courier_data = d.pop("courier_data", UNSET)
        courier_data: list[ListCouriersResponse200CourierDataItem] | Unset = UNSET
        if _courier_data is not UNSET:
            courier_data = []
            for courier_data_item_data in _courier_data:
                courier_data_item = ListCouriersResponse200CourierDataItem.from_dict(courier_data_item_data)



                courier_data.append(courier_data_item)


        list_couriers_response_200 = cls(
            total_courier_count=total_courier_count,
            serviceable_pincodes_count=serviceable_pincodes_count,
            pickup_pincodes_count=pickup_pincodes_count,
            total_rto_count=total_rto_count,
            total_oda_count=total_oda_count,
            courier_data=courier_data,
        )


        list_couriers_response_200.additional_properties = d
        return list_couriers_response_200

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
