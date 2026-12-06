from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.dimensions import Dimensions





T = TypeVar("T", bound="ListChannelListingsResponse200DataItemProduct")



@_attrs_define
class ListChannelListingsResponse200DataItemProduct:
    """ Mapped product weight/dimensions from master catalog (empty strings when unmapped).

        Attributes:
            dimensions (Dimensions | Unset):
            weight (str | Unset):
     """

    dimensions: Dimensions | Unset = UNSET
    weight: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.dimensions import Dimensions # noqa: PLC0415
        dimensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dimensions, Unset):
            dimensions = self.dimensions.to_dict()

        weight = self.weight


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if weight is not UNSET:
            field_dict["weight"] = weight

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dimensions import Dimensions # noqa: PLC0415
        d = dict(src_dict)
        _dimensions = d.pop("dimensions", UNSET)
        dimensions: Dimensions | Unset
        if isinstance(_dimensions,  Unset):
            dimensions = UNSET
        else:
            dimensions = Dimensions.from_dict(_dimensions)




        weight = d.pop("weight", UNSET)

        list_channel_listings_response_200_data_item_product = cls(
            dimensions=dimensions,
            weight=weight,
        )


        list_channel_listings_response_200_data_item_product.additional_properties = d
        return list_channel_listings_response_200_data_item_product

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
