from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_channel_listings_response_200_data_item_channel_inventory_item import ListChannelListingsResponse200DataItemChannelInventoryItem
  from ..models.list_channel_listings_response_200_data_item_inventory_sync_status_item import ListChannelListingsResponse200DataItemInventorySyncStatusItem
  from ..models.list_channel_listings_response_200_data_item_packages_item import ListChannelListingsResponse200DataItemPackagesItem
  from ..models.list_channel_listings_response_200_data_item_product import ListChannelListingsResponse200DataItemProduct





T = TypeVar("T", bound="ListChannelListingsResponse200DataItem")



@_attrs_define
class ListChannelListingsResponse200DataItem:
    """ 
        Attributes:
            id (int | Unset): Listing id.
            title (str | Unset): Listing title on the channel.
            image (None | str | Unset): Image URL; only emitted when hosted on the kr-shipmultichannel-mum bucket, otherwise
                null.
            price (float | Unset): Listing price.
            quantity (str | Unset): Listing quantity; empty string when null.
            sku (str | Unset): Mapped master product SKU; empty string when unmapped.
            channel_sku (str | Unset): SKU on the sales channel.
            channel_id (int | Unset): Channel id.
            channel_name (str | Unset): Name of the channel the listing belongs to.
            base_channel_code (str | Unset): Base channel code of the channel.
            channel_product_id (str | Unset): Product identifier on the channel.
            inventory (str | Unset): Available inventory; '0' when no inventory record.
            synced_on (str | Unset): Formatted last sync time (j M Y h:i A) or 'Never Synced'.
            product (ListChannelListingsResponse200DataItemProduct | Unset): Mapped product weight/dimensions from master
                catalog (empty strings when unmapped).
            category_name (str | Unset): Channel category of the listing.
            packages (list[ListChannelListingsResponse200DataItemPackagesItem] | Unset): Approved, enabled packages of the
                company.
            associate_package (list[int] | Unset): Package ids associated with the mapped product.
            hsn_code (str | Unset): HSN code of the mapped product; empty string when unmapped.
            product_type (str | Unset): 'Product' or the product's service type.
            is_dropship (bool | Unset): Intended to be true when the product has a dropship seller, but because of a known
                defect it is effectively always false.
            channel_inventory (list[ListChannelListingsResponse200DataItemChannelInventoryItem] | Unset): Per-warehouse
                availability of the product. May depend on your account settings.
            inventory_sync_status (list[ListChannelListingsResponse200DataItemInventorySyncStatusItem] | Unset): Inventory
                sync status entries saved on the listing.
     """

    id: int | Unset = UNSET
    title: str | Unset = UNSET
    image: None | str | Unset = UNSET
    price: float | Unset = UNSET
    quantity: str | Unset = UNSET
    sku: str | Unset = UNSET
    channel_sku: str | Unset = UNSET
    channel_id: int | Unset = UNSET
    channel_name: str | Unset = UNSET
    base_channel_code: str | Unset = UNSET
    channel_product_id: str | Unset = UNSET
    inventory: str | Unset = UNSET
    synced_on: str | Unset = UNSET
    product: ListChannelListingsResponse200DataItemProduct | Unset = UNSET
    category_name: str | Unset = UNSET
    packages: list[ListChannelListingsResponse200DataItemPackagesItem] | Unset = UNSET
    associate_package: list[int] | Unset = UNSET
    hsn_code: str | Unset = UNSET
    product_type: str | Unset = UNSET
    is_dropship: bool | Unset = UNSET
    channel_inventory: list[ListChannelListingsResponse200DataItemChannelInventoryItem] | Unset = UNSET
    inventory_sync_status: list[ListChannelListingsResponse200DataItemInventorySyncStatusItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_channel_listings_response_200_data_item_channel_inventory_item import ListChannelListingsResponse200DataItemChannelInventoryItem # noqa: PLC0415
        from ..models.list_channel_listings_response_200_data_item_inventory_sync_status_item import ListChannelListingsResponse200DataItemInventorySyncStatusItem # noqa: PLC0415
        from ..models.list_channel_listings_response_200_data_item_packages_item import ListChannelListingsResponse200DataItemPackagesItem # noqa: PLC0415
        from ..models.list_channel_listings_response_200_data_item_product import ListChannelListingsResponse200DataItemProduct # noqa: PLC0415
        id = self.id

        title = self.title

        image: None | str | Unset
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        price = self.price

        quantity = self.quantity

        sku = self.sku

        channel_sku = self.channel_sku

        channel_id = self.channel_id

        channel_name = self.channel_name

        base_channel_code = self.base_channel_code

        channel_product_id = self.channel_product_id

        inventory = self.inventory

        synced_on = self.synced_on

        product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product, Unset):
            product = self.product.to_dict()

        category_name = self.category_name

        packages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.packages, Unset):
            packages = []
            for packages_item_data in self.packages:
                packages_item = packages_item_data.to_dict()
                packages.append(packages_item)



        associate_package: list[int] | Unset = UNSET
        if not isinstance(self.associate_package, Unset):
            associate_package = self.associate_package



        hsn_code = self.hsn_code

        product_type = self.product_type

        is_dropship = self.is_dropship

        channel_inventory: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.channel_inventory, Unset):
            channel_inventory = []
            for channel_inventory_item_data in self.channel_inventory:
                channel_inventory_item = channel_inventory_item_data.to_dict()
                channel_inventory.append(channel_inventory_item)



        inventory_sync_status: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inventory_sync_status, Unset):
            inventory_sync_status = []
            for inventory_sync_status_item_data in self.inventory_sync_status:
                inventory_sync_status_item = inventory_sync_status_item_data.to_dict()
                inventory_sync_status.append(inventory_sync_status_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if image is not UNSET:
            field_dict["image"] = image
        if price is not UNSET:
            field_dict["price"] = price
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if sku is not UNSET:
            field_dict["sku"] = sku
        if channel_sku is not UNSET:
            field_dict["channel_sku"] = channel_sku
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name
        if base_channel_code is not UNSET:
            field_dict["base_channel_code"] = base_channel_code
        if channel_product_id is not UNSET:
            field_dict["channel_product_id"] = channel_product_id
        if inventory is not UNSET:
            field_dict["inventory"] = inventory
        if synced_on is not UNSET:
            field_dict["synced_on"] = synced_on
        if product is not UNSET:
            field_dict["product"] = product
        if category_name is not UNSET:
            field_dict["category_name"] = category_name
        if packages is not UNSET:
            field_dict["packages"] = packages
        if associate_package is not UNSET:
            field_dict["associate_package"] = associate_package
        if hsn_code is not UNSET:
            field_dict["hsn_code"] = hsn_code
        if product_type is not UNSET:
            field_dict["product_type"] = product_type
        if is_dropship is not UNSET:
            field_dict["is_dropship"] = is_dropship
        if channel_inventory is not UNSET:
            field_dict["channel_inventory"] = channel_inventory
        if inventory_sync_status is not UNSET:
            field_dict["inventory_sync_status"] = inventory_sync_status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_channel_listings_response_200_data_item_channel_inventory_item import ListChannelListingsResponse200DataItemChannelInventoryItem # noqa: PLC0415
        from ..models.list_channel_listings_response_200_data_item_inventory_sync_status_item import ListChannelListingsResponse200DataItemInventorySyncStatusItem # noqa: PLC0415
        from ..models.list_channel_listings_response_200_data_item_packages_item import ListChannelListingsResponse200DataItemPackagesItem # noqa: PLC0415
        from ..models.list_channel_listings_response_200_data_item_product import ListChannelListingsResponse200DataItemProduct # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        title = d.pop("title", UNSET)

        def _parse_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image = _parse_image(d.pop("image", UNSET))


        price = d.pop("price", UNSET)

        quantity = d.pop("quantity", UNSET)

        sku = d.pop("sku", UNSET)

        channel_sku = d.pop("channel_sku", UNSET)

        channel_id = d.pop("channel_id", UNSET)

        channel_name = d.pop("channel_name", UNSET)

        base_channel_code = d.pop("base_channel_code", UNSET)

        channel_product_id = d.pop("channel_product_id", UNSET)

        inventory = d.pop("inventory", UNSET)

        synced_on = d.pop("synced_on", UNSET)

        _product = d.pop("product", UNSET)
        product: ListChannelListingsResponse200DataItemProduct | Unset
        if isinstance(_product,  Unset):
            product = UNSET
        else:
            product = ListChannelListingsResponse200DataItemProduct.from_dict(_product)




        category_name = d.pop("category_name", UNSET)

        _packages = d.pop("packages", UNSET)
        packages: list[ListChannelListingsResponse200DataItemPackagesItem] | Unset = UNSET
        if _packages is not UNSET:
            packages = []
            for packages_item_data in _packages:
                packages_item = ListChannelListingsResponse200DataItemPackagesItem.from_dict(packages_item_data)



                packages.append(packages_item)


        associate_package = cast(list[int], d.pop("associate_package", UNSET))


        hsn_code = d.pop("hsn_code", UNSET)

        product_type = d.pop("product_type", UNSET)

        is_dropship = d.pop("is_dropship", UNSET)

        _channel_inventory = d.pop("channel_inventory", UNSET)
        channel_inventory: list[ListChannelListingsResponse200DataItemChannelInventoryItem] | Unset = UNSET
        if _channel_inventory is not UNSET:
            channel_inventory = []
            for channel_inventory_item_data in _channel_inventory:
                channel_inventory_item = ListChannelListingsResponse200DataItemChannelInventoryItem.from_dict(channel_inventory_item_data)



                channel_inventory.append(channel_inventory_item)


        _inventory_sync_status = d.pop("inventory_sync_status", UNSET)
        inventory_sync_status: list[ListChannelListingsResponse200DataItemInventorySyncStatusItem] | Unset = UNSET
        if _inventory_sync_status is not UNSET:
            inventory_sync_status = []
            for inventory_sync_status_item_data in _inventory_sync_status:
                inventory_sync_status_item = ListChannelListingsResponse200DataItemInventorySyncStatusItem.from_dict(inventory_sync_status_item_data)



                inventory_sync_status.append(inventory_sync_status_item)


        list_channel_listings_response_200_data_item = cls(
            id=id,
            title=title,
            image=image,
            price=price,
            quantity=quantity,
            sku=sku,
            channel_sku=channel_sku,
            channel_id=channel_id,
            channel_name=channel_name,
            base_channel_code=base_channel_code,
            channel_product_id=channel_product_id,
            inventory=inventory,
            synced_on=synced_on,
            product=product,
            category_name=category_name,
            packages=packages,
            associate_package=associate_package,
            hsn_code=hsn_code,
            product_type=product_type,
            is_dropship=is_dropship,
            channel_inventory=channel_inventory,
            inventory_sync_status=inventory_sync_status,
        )


        list_channel_listings_response_200_data_item.additional_properties = d
        return list_channel_listings_response_200_data_item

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
