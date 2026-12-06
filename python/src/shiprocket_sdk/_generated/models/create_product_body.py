from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_product_body_imei_serialnumber import check_create_product_body_imei_serialnumber
from ..models.create_product_body_imei_serialnumber import CreateProductBodyImeiSerialnumber
from ..models.create_product_body_status import check_create_product_body_status
from ..models.create_product_body_status import CreateProductBodyStatus
from ..models.create_product_body_type import check_create_product_body_type
from ..models.create_product_body_type import CreateProductBodyType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_product_body_qc_details import CreateProductBodyQcDetails





T = TypeVar("T", bound="CreateProductBody")



@_attrs_define
class CreateProductBody:
    """ 
        Attributes:
            name (str): Name of the product. Required; max 200 characters.
            sku (str): Unique SKU for the company (3-50 chars, must not start with zero; uniqueness is checked against non-
                ad-hoc products).
            category_code (str): You can add a category code to your Shiprocket account from 'add category'. Required; must
                be one of your categories.
            type_ (CreateProductBodyType): Product type: `Single` or `Combo` (`Multiple` is not accepted). At present every
                product is stored as Single, whatever value you send.
            tax_code (str | Unset): Tax class code of the product; it must be one of the tax classes set up in your account
                (letters, digits and dashes).
            qty (int | Unset): Opening inventory quantity of the product. Required when type is Single; defaults to 0.
            mrp (float | Unset): Maximum Retail Price: the maximum price the product can be sold at. Numeric.
            cost_price (float | Unset): The manufacture cost price of the product. Numeric, not validated.
            low_stock (int | Unset): Specifies the quantity at which the low stock notification should come on. Numeric;
                defaults to 0.
            length (float | Unset): The length of the product in cms. Numeric; defaults to 10 when empty.
            width (float | Unset): The width of the product in cms. Numeric; defaults to 10 when empty.
            height (float | Unset): The height of the product in cms. Numeric; defaults to 10 when empty.
            weight (float | Unset): The weight of the product in kgs. Numeric; defaults to 0.5 when empty.
            color (str | Unset): The colour of the product; letters only. The pickup agent cross-checks it against the
                product received from the buyer.
            image_url (str | Unset): URL of the product image. Must be a valid URL.
            ean (str | Unset): European Article Number - a barcode for product identification. 12 or 13 digits.
            upc (str | Unset): Universal Product Code - barcode for product identification which is used across the world.
                Exactly 12 digits.
            isbn (str | Unset): International Standard Book Number – Identification barcode for books, magazines, e-books
                and other published media. It is 13 digits long.
            hsn (str | Unset): HSN code. Required, and at least 3 characters, when your account is on the fulfilment
                programme.
            brand (str | Unset): The product brand name. The pickup agent cross-checks it against the brand visible on the
                item or its packaging.
            description (str | Unset): Gives a description of the product.
            size (str | Unset): The size of the product. The pickup agent cross-checks it against the size on the label or
                tag.
            imei_serialnumber (CreateProductBodyImeiSerialnumber | Unset): How the product is tracked: `IMEI` or
                `SerialNumber`. Ignored when your account has no matching custom field.
            status (CreateProductBodyStatus | Unset): Whether the product is active: `1` (active, the default) or `0`
                (inactive). Inactive products do not count towards the SKU limit of your plan; an active product is refused when
                the limit is used up.
            qc_details (CreateProductBodyQcDetails | Unset): Quality-check details to register with the product.
                `product_image` is always required and `serial_no` cannot be sent together with `product_imei`.
     """

    name: str
    sku: str
    category_code: str
    type_: CreateProductBodyType
    tax_code: str | Unset = UNSET
    qty: int | Unset = UNSET
    mrp: float | Unset = UNSET
    cost_price: float | Unset = UNSET
    low_stock: int | Unset = UNSET
    length: float | Unset = UNSET
    width: float | Unset = UNSET
    height: float | Unset = UNSET
    weight: float | Unset = UNSET
    color: str | Unset = UNSET
    image_url: str | Unset = UNSET
    ean: str | Unset = UNSET
    upc: str | Unset = UNSET
    isbn: str | Unset = UNSET
    hsn: str | Unset = UNSET
    brand: str | Unset = UNSET
    description: str | Unset = UNSET
    size: str | Unset = UNSET
    imei_serialnumber: CreateProductBodyImeiSerialnumber | Unset = UNSET
    status: CreateProductBodyStatus | Unset = UNSET
    qc_details: CreateProductBodyQcDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_product_body_qc_details import CreateProductBodyQcDetails # noqa: PLC0415
        name = self.name

        sku = self.sku

        category_code = self.category_code

        type_: str = self.type_

        tax_code = self.tax_code

        qty = self.qty

        mrp = self.mrp

        cost_price = self.cost_price

        low_stock = self.low_stock

        length = self.length

        width = self.width

        height = self.height

        weight = self.weight

        color = self.color

        image_url = self.image_url

        ean = self.ean

        upc = self.upc

        isbn = self.isbn

        hsn = self.hsn

        brand = self.brand

        description = self.description

        size = self.size

        imei_serialnumber: str | Unset = UNSET
        if not isinstance(self.imei_serialnumber, Unset):
            imei_serialnumber = self.imei_serialnumber


        status: int | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        qc_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.qc_details, Unset):
            qc_details = self.qc_details.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "sku": sku,
            "category_code": category_code,
            "type": type_,
        })
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if qty is not UNSET:
            field_dict["qty"] = qty
        if mrp is not UNSET:
            field_dict["mrp"] = mrp
        if cost_price is not UNSET:
            field_dict["cost_price"] = cost_price
        if low_stock is not UNSET:
            field_dict["low_stock"] = low_stock
        if length is not UNSET:
            field_dict["length"] = length
        if width is not UNSET:
            field_dict["width"] = width
        if height is not UNSET:
            field_dict["height"] = height
        if weight is not UNSET:
            field_dict["weight"] = weight
        if color is not UNSET:
            field_dict["color"] = color
        if image_url is not UNSET:
            field_dict["image_url"] = image_url
        if ean is not UNSET:
            field_dict["ean"] = ean
        if upc is not UNSET:
            field_dict["upc"] = upc
        if isbn is not UNSET:
            field_dict["isbn"] = isbn
        if hsn is not UNSET:
            field_dict["hsn"] = hsn
        if brand is not UNSET:
            field_dict["brand"] = brand
        if description is not UNSET:
            field_dict["description"] = description
        if size is not UNSET:
            field_dict["size"] = size
        if imei_serialnumber is not UNSET:
            field_dict["imei_serialnumber"] = imei_serialnumber
        if status is not UNSET:
            field_dict["status"] = status
        if qc_details is not UNSET:
            field_dict["qc_details"] = qc_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_product_body_qc_details import CreateProductBodyQcDetails # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        sku = d.pop("sku")

        category_code = d.pop("category_code")

        type_ = check_create_product_body_type(d.pop("type"))




        tax_code = d.pop("tax_code", UNSET)

        qty = d.pop("qty", UNSET)

        mrp = d.pop("mrp", UNSET)

        cost_price = d.pop("cost_price", UNSET)

        low_stock = d.pop("low_stock", UNSET)

        length = d.pop("length", UNSET)

        width = d.pop("width", UNSET)

        height = d.pop("height", UNSET)

        weight = d.pop("weight", UNSET)

        color = d.pop("color", UNSET)

        image_url = d.pop("image_url", UNSET)

        ean = d.pop("ean", UNSET)

        upc = d.pop("upc", UNSET)

        isbn = d.pop("isbn", UNSET)

        hsn = d.pop("hsn", UNSET)

        brand = d.pop("brand", UNSET)

        description = d.pop("description", UNSET)

        size = d.pop("size", UNSET)

        _imei_serialnumber = d.pop("imei_serialnumber", UNSET)
        imei_serialnumber: CreateProductBodyImeiSerialnumber | Unset
        if isinstance(_imei_serialnumber,  Unset):
            imei_serialnumber = UNSET
        else:
            imei_serialnumber = check_create_product_body_imei_serialnumber(_imei_serialnumber)




        _status = d.pop("status", UNSET)
        status: CreateProductBodyStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_create_product_body_status(_status)




        _qc_details = d.pop("qc_details", UNSET)
        qc_details: CreateProductBodyQcDetails | Unset
        if isinstance(_qc_details,  Unset):
            qc_details = UNSET
        else:
            qc_details = CreateProductBodyQcDetails.from_dict(_qc_details)




        create_product_body = cls(
            name=name,
            sku=sku,
            category_code=category_code,
            type_=type_,
            tax_code=tax_code,
            qty=qty,
            mrp=mrp,
            cost_price=cost_price,
            low_stock=low_stock,
            length=length,
            width=width,
            height=height,
            weight=weight,
            color=color,
            image_url=image_url,
            ean=ean,
            upc=upc,
            isbn=isbn,
            hsn=hsn,
            brand=brand,
            description=description,
            size=size,
            imei_serialnumber=imei_serialnumber,
            status=status,
            qc_details=qc_details,
        )


        create_product_body.additional_properties = d
        return create_product_body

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
