from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.order_product_qc_item_qc_values_qc_brand import OrderProductQcItemQcValuesQcBrand
  from ..models.order_product_qc_item_qc_values_qc_color import OrderProductQcItemQcValuesQcColor
  from ..models.order_product_qc_item_qc_values_qc_product_image import OrderProductQcItemQcValuesQcProductImage
  from ..models.order_product_qc_item_qc_values_qc_product_name import OrderProductQcItemQcValuesQcProductName
  from ..models.order_product_qc_item_qc_values_qc_size import OrderProductQcItemQcValuesQcSize





T = TypeVar("T", bound="OrderProductQcItemQcValues")



@_attrs_define
class OrderProductQcItemQcValues:
    """ The quality-check attributes recorded for the product.

        Attributes:
            qc_product_name (OrderProductQcItemQcValuesQcProductName | Unset): The product name recorded for the QC check.
            qc_size (OrderProductQcItemQcValuesQcSize | Unset): The size recorded for the QC check.
            qc_color (OrderProductQcItemQcValuesQcColor | Unset): The colour recorded for the QC check.
            qc_brand (OrderProductQcItemQcValuesQcBrand | Unset): The brand recorded for the QC check.
            qc_product_image (OrderProductQcItemQcValuesQcProductImage | Unset): The product image recorded for the QC
                check.
     """

    qc_product_name: OrderProductQcItemQcValuesQcProductName | Unset = UNSET
    qc_size: OrderProductQcItemQcValuesQcSize | Unset = UNSET
    qc_color: OrderProductQcItemQcValuesQcColor | Unset = UNSET
    qc_brand: OrderProductQcItemQcValuesQcBrand | Unset = UNSET
    qc_product_image: OrderProductQcItemQcValuesQcProductImage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_product_qc_item_qc_values_qc_brand import OrderProductQcItemQcValuesQcBrand # noqa: PLC0415
        from ..models.order_product_qc_item_qc_values_qc_color import OrderProductQcItemQcValuesQcColor # noqa: PLC0415
        from ..models.order_product_qc_item_qc_values_qc_product_image import OrderProductQcItemQcValuesQcProductImage # noqa: PLC0415
        from ..models.order_product_qc_item_qc_values_qc_product_name import OrderProductQcItemQcValuesQcProductName # noqa: PLC0415
        from ..models.order_product_qc_item_qc_values_qc_size import OrderProductQcItemQcValuesQcSize # noqa: PLC0415
        qc_product_name: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_product_name, Unset):
            qc_product_name = self.qc_product_name.to_dict()

        qc_size: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_size, Unset):
            qc_size = self.qc_size.to_dict()

        qc_color: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_color, Unset):
            qc_color = self.qc_color.to_dict()

        qc_brand: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_brand, Unset):
            qc_brand = self.qc_brand.to_dict()

        qc_product_image: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_product_image, Unset):
            qc_product_image = self.qc_product_image.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if qc_product_name is not UNSET:
            field_dict["qc_product_name"] = qc_product_name
        if qc_size is not UNSET:
            field_dict["qc_size"] = qc_size
        if qc_color is not UNSET:
            field_dict["qc_color"] = qc_color
        if qc_brand is not UNSET:
            field_dict["qc_brand"] = qc_brand
        if qc_product_image is not UNSET:
            field_dict["qc_product_image"] = qc_product_image

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_product_qc_item_qc_values_qc_brand import OrderProductQcItemQcValuesQcBrand # noqa: PLC0415
        from ..models.order_product_qc_item_qc_values_qc_color import OrderProductQcItemQcValuesQcColor # noqa: PLC0415
        from ..models.order_product_qc_item_qc_values_qc_product_image import OrderProductQcItemQcValuesQcProductImage # noqa: PLC0415
        from ..models.order_product_qc_item_qc_values_qc_product_name import OrderProductQcItemQcValuesQcProductName # noqa: PLC0415
        from ..models.order_product_qc_item_qc_values_qc_size import OrderProductQcItemQcValuesQcSize # noqa: PLC0415
        d = dict(src_dict)
        _qc_product_name = d.pop("qc_product_name", UNSET)
        qc_product_name: OrderProductQcItemQcValuesQcProductName | Unset
        if isinstance(_qc_product_name,  Unset):
            qc_product_name = UNSET
        else:
            qc_product_name = OrderProductQcItemQcValuesQcProductName.from_dict(_qc_product_name)




        _qc_size = d.pop("qc_size", UNSET)
        qc_size: OrderProductQcItemQcValuesQcSize | Unset
        if isinstance(_qc_size,  Unset):
            qc_size = UNSET
        else:
            qc_size = OrderProductQcItemQcValuesQcSize.from_dict(_qc_size)




        _qc_color = d.pop("qc_color", UNSET)
        qc_color: OrderProductQcItemQcValuesQcColor | Unset
        if isinstance(_qc_color,  Unset):
            qc_color = UNSET
        else:
            qc_color = OrderProductQcItemQcValuesQcColor.from_dict(_qc_color)




        _qc_brand = d.pop("qc_brand", UNSET)
        qc_brand: OrderProductQcItemQcValuesQcBrand | Unset
        if isinstance(_qc_brand,  Unset):
            qc_brand = UNSET
        else:
            qc_brand = OrderProductQcItemQcValuesQcBrand.from_dict(_qc_brand)




        _qc_product_image = d.pop("qc_product_image", UNSET)
        qc_product_image: OrderProductQcItemQcValuesQcProductImage | Unset
        if isinstance(_qc_product_image,  Unset):
            qc_product_image = UNSET
        else:
            qc_product_image = OrderProductQcItemQcValuesQcProductImage.from_dict(_qc_product_image)




        order_product_qc_item_qc_values = cls(
            qc_product_name=qc_product_name,
            qc_size=qc_size,
            qc_color=qc_color,
            qc_brand=qc_brand,
            qc_product_image=qc_product_image,
        )


        order_product_qc_item_qc_values.additional_properties = d
        return order_product_qc_item_qc_values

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
