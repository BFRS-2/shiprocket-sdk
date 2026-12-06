from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MapChannelProductBody")



@_attrs_define
class MapChannelProductBody:
    """ 
        Attributes:
            product_id (int): The id of the item in the master catalogue. Required; must be an active product of your
                catalogue (400 'Product ID not found' otherwise).
            listing_id (int): The id of the product in the channel catalogue. Required; must be an unmapped listing of your
                account (400 'Listing ID not found' / 'Listing already mapped' otherwise).
     """

    product_id: int
    listing_id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        product_id = self.product_id

        listing_id = self.listing_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "product_id": product_id,
            "listing_id": listing_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_id = d.pop("product_id")

        listing_id = d.pop("listing_id")

        map_channel_product_body = cls(
            product_id=product_id,
            listing_id=listing_id,
        )


        map_channel_product_body.additional_properties = d
        return map_channel_product_body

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
