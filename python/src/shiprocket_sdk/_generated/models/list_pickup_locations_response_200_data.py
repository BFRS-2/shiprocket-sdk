from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_pickup_locations_response_200_data_recent_addresses_item import ListPickupLocationsResponse200DataRecentAddressesItem
  from ..models.pickup_location import PickupLocation





T = TypeVar("T", bound="ListPickupLocationsResponse200Data")



@_attrs_define
class ListPickupLocationsResponse200Data:
    """ The pickup addresses and the counters that go with them.

        Attributes:
            shipping_address (list[PickupLocation] | Unset): One entry per pickup address.
            allow_more (str | Unset): Whether more pickup addresses can be added to the account.
            is_blackbox_seller (bool | Unset): Whether the account is on the packaged-shipping programme.
            company_name (str | Unset): Your company name.
            recent_addresses (list[ListPickupLocationsResponse200DataRecentAddressesItem] | Unset): The pickup addresses
                used by your most recent orders, when you asked for them with `recent_addresses` or `return_order_creation`.
     """

    shipping_address: list[PickupLocation] | Unset = UNSET
    allow_more: str | Unset = UNSET
    is_blackbox_seller: bool | Unset = UNSET
    company_name: str | Unset = UNSET
    recent_addresses: list[ListPickupLocationsResponse200DataRecentAddressesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_pickup_locations_response_200_data_recent_addresses_item import ListPickupLocationsResponse200DataRecentAddressesItem # noqa: PLC0415
        from ..models.pickup_location import PickupLocation # noqa: PLC0415
        shipping_address: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.shipping_address, Unset):
            shipping_address = []
            for shipping_address_item_data in self.shipping_address:
                shipping_address_item = shipping_address_item_data.to_dict()
                shipping_address.append(shipping_address_item)



        allow_more = self.allow_more

        is_blackbox_seller = self.is_blackbox_seller

        company_name = self.company_name

        recent_addresses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recent_addresses, Unset):
            recent_addresses = []
            for recent_addresses_item_data in self.recent_addresses:
                recent_addresses_item = recent_addresses_item_data.to_dict()
                recent_addresses.append(recent_addresses_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if shipping_address is not UNSET:
            field_dict["shipping_address"] = shipping_address
        if allow_more is not UNSET:
            field_dict["allow_more"] = allow_more
        if is_blackbox_seller is not UNSET:
            field_dict["is_blackbox_seller"] = is_blackbox_seller
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if recent_addresses is not UNSET:
            field_dict["recent_addresses"] = recent_addresses

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_pickup_locations_response_200_data_recent_addresses_item import ListPickupLocationsResponse200DataRecentAddressesItem # noqa: PLC0415
        from ..models.pickup_location import PickupLocation # noqa: PLC0415
        d = dict(src_dict)
        _shipping_address = d.pop("shipping_address", UNSET)
        shipping_address: list[PickupLocation] | Unset = UNSET
        if _shipping_address is not UNSET:
            shipping_address = []
            for shipping_address_item_data in _shipping_address:
                shipping_address_item = PickupLocation.from_dict(shipping_address_item_data)



                shipping_address.append(shipping_address_item)


        allow_more = d.pop("allow_more", UNSET)

        is_blackbox_seller = d.pop("is_blackbox_seller", UNSET)

        company_name = d.pop("company_name", UNSET)

        _recent_addresses = d.pop("recent_addresses", UNSET)
        recent_addresses: list[ListPickupLocationsResponse200DataRecentAddressesItem] | Unset = UNSET
        if _recent_addresses is not UNSET:
            recent_addresses = []
            for recent_addresses_item_data in _recent_addresses:
                recent_addresses_item = ListPickupLocationsResponse200DataRecentAddressesItem.from_dict(recent_addresses_item_data)



                recent_addresses.append(recent_addresses_item)


        list_pickup_locations_response_200_data = cls(
            shipping_address=shipping_address,
            allow_more=allow_more,
            is_blackbox_seller=is_blackbox_seller,
            company_name=company_name,
            recent_addresses=recent_addresses,
        )


        list_pickup_locations_response_200_data.additional_properties = d
        return list_pickup_locations_response_200_data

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
