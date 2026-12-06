from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_custom_channel_response_200_channel_data_base_channel_code import check_create_custom_channel_response_200_channel_data_base_channel_code
from ..models.create_custom_channel_response_200_channel_data_base_channel_code import CreateCustomChannelResponse200ChannelDataBaseChannelCode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_custom_channel_response_200_channel_data_auth_type_1 import CreateCustomChannelResponse200ChannelDataAuthType1
  from ..models.create_custom_channel_response_200_channel_data_mapped_order_statuses_item import CreateCustomChannelResponse200ChannelDataMappedOrderStatusesItem
  from ..models.create_custom_channel_response_200_channel_data_settings_type_1 import CreateCustomChannelResponse200ChannelDataSettingsType1





T = TypeVar("T", bound="CreateCustomChannelResponse200ChannelData")



@_attrs_define
class CreateCustomChannelResponse200ChannelData:
    """ Every field you sent in the request (body and query string), repeated as you sent it, plus the values set for a
    custom channel. It shows what you sent, not what was stored — for example, a brand name that is not in English is
    repeated here but saved as blank.

        Attributes:
            name (str | Unset): Channel name as you sent it.
            brand_name (str | Unset): Brand name as you sent it, when sent.
            brand_logo (str | Unset): Brand logo URL as you sent it, when sent.
            order_status_mapper (bool | Unset): As you sent it, when sent.
            payment_status_mapper (bool | Unset): As you sent it, when sent.
            base_channel_code (CreateCustomChannelResponse200ChannelDataBaseChannelCode | Unset): Channel type. Always `CS`
                (custom channel).
            orders_sync (bool | Unset): Order sync is always off for a custom channel.
            inventory_sync (bool | Unset): Inventory sync is always off for a custom channel.
            catalog_sync (bool | Unset): Catalogue sync is always off for a custom channel.
            auth (CreateCustomChannelResponse200ChannelDataAuthType1 | list[Any] | Unset): Empty (`[]`) unless you send
                `auth`; a sent auth object is stored and repeated here.
            settings (CreateCustomChannelResponse200ChannelDataSettingsType1 | list[Any] | Unset): Empty (`[]`) unless you
                sent it.
            mapped_order_statuses (list[CreateCustomChannelResponse200ChannelDataMappedOrderStatusesItem] | Unset):
                Shiprocket order statuses mapped for this channel. When you do not send it, the default list used when you
                create a custom channel from the panel is filled in.
     """

    name: str | Unset = UNSET
    brand_name: str | Unset = UNSET
    brand_logo: str | Unset = UNSET
    order_status_mapper: bool | Unset = UNSET
    payment_status_mapper: bool | Unset = UNSET
    base_channel_code: CreateCustomChannelResponse200ChannelDataBaseChannelCode | Unset = UNSET
    orders_sync: bool | Unset = UNSET
    inventory_sync: bool | Unset = UNSET
    catalog_sync: bool | Unset = UNSET
    auth: CreateCustomChannelResponse200ChannelDataAuthType1 | list[Any] | Unset = UNSET
    settings: CreateCustomChannelResponse200ChannelDataSettingsType1 | list[Any] | Unset = UNSET
    mapped_order_statuses: list[CreateCustomChannelResponse200ChannelDataMappedOrderStatusesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_custom_channel_response_200_channel_data_auth_type_1 import CreateCustomChannelResponse200ChannelDataAuthType1 # noqa: PLC0415
        from ..models.create_custom_channel_response_200_channel_data_mapped_order_statuses_item import CreateCustomChannelResponse200ChannelDataMappedOrderStatusesItem # noqa: PLC0415
        from ..models.create_custom_channel_response_200_channel_data_settings_type_1 import CreateCustomChannelResponse200ChannelDataSettingsType1 # noqa: PLC0415
        name = self.name

        brand_name = self.brand_name

        brand_logo = self.brand_logo

        order_status_mapper = self.order_status_mapper

        payment_status_mapper = self.payment_status_mapper

        base_channel_code: str | Unset = UNSET
        if not isinstance(self.base_channel_code, Unset):
            base_channel_code = self.base_channel_code


        orders_sync = self.orders_sync

        inventory_sync = self.inventory_sync

        catalog_sync = self.catalog_sync

        auth: dict[str, Any] | list[Any] | Unset
        if isinstance(self.auth, Unset):
            auth = UNSET
        elif isinstance(self.auth, list):
            auth = self.auth


        else:
            auth = self.auth.to_dict()


        settings: dict[str, Any] | list[Any] | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, list):
            settings = self.settings


        else:
            settings = self.settings.to_dict()


        mapped_order_statuses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mapped_order_statuses, Unset):
            mapped_order_statuses = []
            for mapped_order_statuses_item_data in self.mapped_order_statuses:
                mapped_order_statuses_item = mapped_order_statuses_item_data.to_dict()
                mapped_order_statuses.append(mapped_order_statuses_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if brand_name is not UNSET:
            field_dict["brand_name"] = brand_name
        if brand_logo is not UNSET:
            field_dict["brand_logo"] = brand_logo
        if order_status_mapper is not UNSET:
            field_dict["order_status_mapper"] = order_status_mapper
        if payment_status_mapper is not UNSET:
            field_dict["payment_status_mapper"] = payment_status_mapper
        if base_channel_code is not UNSET:
            field_dict["base_channel_code"] = base_channel_code
        if orders_sync is not UNSET:
            field_dict["orders_sync"] = orders_sync
        if inventory_sync is not UNSET:
            field_dict["inventory_sync"] = inventory_sync
        if catalog_sync is not UNSET:
            field_dict["catalog_sync"] = catalog_sync
        if auth is not UNSET:
            field_dict["auth"] = auth
        if settings is not UNSET:
            field_dict["settings"] = settings
        if mapped_order_statuses is not UNSET:
            field_dict["mapped_order_statuses"] = mapped_order_statuses

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_custom_channel_response_200_channel_data_auth_type_1 import CreateCustomChannelResponse200ChannelDataAuthType1 # noqa: PLC0415
        from ..models.create_custom_channel_response_200_channel_data_mapped_order_statuses_item import CreateCustomChannelResponse200ChannelDataMappedOrderStatusesItem # noqa: PLC0415
        from ..models.create_custom_channel_response_200_channel_data_settings_type_1 import CreateCustomChannelResponse200ChannelDataSettingsType1 # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        brand_name = d.pop("brand_name", UNSET)

        brand_logo = d.pop("brand_logo", UNSET)

        order_status_mapper = d.pop("order_status_mapper", UNSET)

        payment_status_mapper = d.pop("payment_status_mapper", UNSET)

        _base_channel_code = d.pop("base_channel_code", UNSET)
        base_channel_code: CreateCustomChannelResponse200ChannelDataBaseChannelCode | Unset
        if isinstance(_base_channel_code,  Unset):
            base_channel_code = UNSET
        else:
            base_channel_code = check_create_custom_channel_response_200_channel_data_base_channel_code(_base_channel_code)




        orders_sync = d.pop("orders_sync", UNSET)

        inventory_sync = d.pop("inventory_sync", UNSET)

        catalog_sync = d.pop("catalog_sync", UNSET)

        def _parse_auth(data: object) -> CreateCustomChannelResponse200ChannelDataAuthType1 | list[Any] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                auth_type_0 = cast(list[Any], data)

                return auth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            auth_type_1 = CreateCustomChannelResponse200ChannelDataAuthType1.from_dict(data)



            return auth_type_1

        auth = _parse_auth(d.pop("auth", UNSET))


        def _parse_settings(data: object) -> CreateCustomChannelResponse200ChannelDataSettingsType1 | list[Any] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                settings_type_0 = cast(list[Any], data)

                return settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            settings_type_1 = CreateCustomChannelResponse200ChannelDataSettingsType1.from_dict(data)



            return settings_type_1

        settings = _parse_settings(d.pop("settings", UNSET))


        _mapped_order_statuses = d.pop("mapped_order_statuses", UNSET)
        mapped_order_statuses: list[CreateCustomChannelResponse200ChannelDataMappedOrderStatusesItem] | Unset = UNSET
        if _mapped_order_statuses is not UNSET:
            mapped_order_statuses = []
            for mapped_order_statuses_item_data in _mapped_order_statuses:
                mapped_order_statuses_item = CreateCustomChannelResponse200ChannelDataMappedOrderStatusesItem.from_dict(mapped_order_statuses_item_data)



                mapped_order_statuses.append(mapped_order_statuses_item)


        create_custom_channel_response_200_channel_data = cls(
            name=name,
            brand_name=brand_name,
            brand_logo=brand_logo,
            order_status_mapper=order_status_mapper,
            payment_status_mapper=payment_status_mapper,
            base_channel_code=base_channel_code,
            orders_sync=orders_sync,
            inventory_sync=inventory_sync,
            catalog_sync=catalog_sync,
            auth=auth,
            settings=settings,
            mapped_order_statuses=mapped_order_statuses,
        )


        create_custom_channel_response_200_channel_data.additional_properties = d
        return create_custom_channel_response_200_channel_data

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
