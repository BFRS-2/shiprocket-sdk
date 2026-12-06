from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.order_product_qc_item_qc_values import OrderProductQcItemQcValues





T = TypeVar("T", bound="OrderProductQcItem")



@_attrs_define
class OrderProductQcItem:
    """ 
        Attributes:
            product_id (int | Unset): Product the quality-check values belong to.
            qc_values (OrderProductQcItemQcValues | Unset): The quality-check attributes recorded for the product.
     """

    product_id: int | Unset = UNSET
    qc_values: OrderProductQcItemQcValues | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_product_qc_item_qc_values import OrderProductQcItemQcValues # noqa: PLC0415
        product_id = self.product_id

        qc_values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_values, Unset):
            qc_values = self.qc_values.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if qc_values is not UNSET:
            field_dict["qc_values"] = qc_values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_product_qc_item_qc_values import OrderProductQcItemQcValues # noqa: PLC0415
        d = dict(src_dict)
        product_id = d.pop("product_id", UNSET)

        _qc_values = d.pop("qc_values", UNSET)
        qc_values: OrderProductQcItemQcValues | Unset
        if isinstance(_qc_values,  Unset):
            qc_values = UNSET
        else:
            qc_values = OrderProductQcItemQcValues.from_dict(_qc_values)




        order_product_qc_item = cls(
            product_id=product_id,
            qc_values=qc_values,
        )


        order_product_qc_item.additional_properties = d
        return order_product_qc_item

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
