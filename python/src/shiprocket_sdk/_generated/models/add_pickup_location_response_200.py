from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pickup_address import PickupAddress





T = TypeVar("T", bound="AddPickupLocationResponse200")



@_attrs_define
class AddPickupLocationResponse200:
    """ 
        Attributes:
            success (bool | Unset): True when the address was created.
            address (PickupAddress | Unset): The pickup address as it was stored.
            pickup_id (int | Unset): Id of the new pickup address. Use it wherever an address id is asked for.
            company_name (str | Unset): Your company name.
            full_name (str | Unset): Your name.
     """

    success: bool | Unset = UNSET
    address: PickupAddress | Unset = UNSET
    pickup_id: int | Unset = UNSET
    company_name: str | Unset = UNSET
    full_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pickup_address import PickupAddress # noqa: PLC0415
        success = self.success

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        pickup_id = self.pickup_id

        company_name = self.company_name

        full_name = self.full_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if success is not UNSET:
            field_dict["success"] = success
        if address is not UNSET:
            field_dict["address"] = address
        if pickup_id is not UNSET:
            field_dict["pickup_id"] = pickup_id
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if full_name is not UNSET:
            field_dict["full_name"] = full_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pickup_address import PickupAddress # noqa: PLC0415
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        _address = d.pop("address", UNSET)
        address: PickupAddress | Unset
        if isinstance(_address,  Unset):
            address = UNSET
        else:
            address = PickupAddress.from_dict(_address)




        pickup_id = d.pop("pickup_id", UNSET)

        company_name = d.pop("company_name", UNSET)

        full_name = d.pop("full_name", UNSET)

        add_pickup_location_response_200 = cls(
            success=success,
            address=address,
            pickup_id=pickup_id,
            company_name=company_name,
            full_name=full_name,
        )


        add_pickup_location_response_200.additional_properties = d
        return add_pickup_location_response_200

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
