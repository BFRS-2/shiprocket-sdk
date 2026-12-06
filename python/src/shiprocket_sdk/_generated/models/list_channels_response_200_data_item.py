from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_channels_response_200_data_item_status import check_list_channels_response_200_data_item_status
from ..models.list_channels_response_200_data_item_status import ListChannelsResponse200DataItemStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_channels_response_200_data_item_auth_type_0 import ListChannelsResponse200DataItemAuthType0
  from ..models.list_channels_response_200_data_item_base_channel import ListChannelsResponse200DataItemBaseChannel
  from ..models.list_channels_response_200_data_item_connection_response_type_1 import ListChannelsResponse200DataItemConnectionResponseType1
  from ..models.list_channels_response_200_data_item_order_status_mapper_type_1 import ListChannelsResponse200DataItemOrderStatusMapperType1
  from ..models.list_channels_response_200_data_item_payment_status_mapper_type_1 import ListChannelsResponse200DataItemPaymentStatusMapperType1
  from ..models.list_channels_response_200_data_item_settings import ListChannelsResponse200DataItemSettings





T = TypeVar("T", bound="ListChannelsResponse200DataItem")



@_attrs_define
class ListChannelsResponse200DataItem:
    """ 
        Attributes:
            id (int | Unset): Channel ID.
            name (str | Unset): Channel name.
            status (ListChannelsResponse200DataItemStatus | Unset): Human-readable status derived from status_code (0/1/2).
            connection_response (ListChannelsResponse200DataItemConnectionResponseType1 | None | str | Unset): Last
                connection-log response when the channel is disconnected; null for an excluded company.
            channel_updated_at (str | Unset): Last update timestamp; ISO-like 'Y-m-d H:i:s' for external/app requests,
                'j-M-Y h:i A' otherwise.
            status_code (int | Unset): Raw status: 0 inactive, 1 active, 2 incomplete.
            settings (ListChannelsResponse200DataItemSettings | Unset): Channel settings; base fields always present, others
                depend on base channel type and stored settings.
            auth (list[str] | ListChannelsResponse200DataItemAuthType0 | Unset): Channel credentials. Shopify exposes only
                store_url; encrypted channel types return an empty array; Amazon is limited to seller_id, marketplace_id and
                mws_auth_token; other protected fields are masked.
            connection (int | Unset):
            orders_sync (int | Unset):
            inventory_sync (int | Unset):
            catalog_sync (int | Unset):
            orders_synced_on (str | Unset): 'd M, h:i A' timestamp, 'Never Synced', 'Not Available', or 'Orders Sync is
                Off.'
            inventory_synced_on (str | Unset): 'd M, h:i A' timestamp, 'Never Synced', 'Not Available', or 'Inventory Sync
                is Off.'
            base_channel_code (str | Unset):
            base_channel (ListChannelsResponse200DataItemBaseChannel | Unset):
            catalog_synced_on (str | Unset): 'd M, h:i A' formatted timestamp.
            order_status_mapper (list[str] | ListChannelsResponse200DataItemOrderStatusMapperType1 | str | Unset):
            payment_status_mapper (list[str] | ListChannelsResponse200DataItemPaymentStatusMapperType1 | str | Unset):
            brand_name (str | Unset):
            brand_logo (str | Unset):
            store_name (str | Unset): Display label for the channel, built from its brand name and name (for example 'Brand
                (Channel name)'); empty only when both are empty.
            brand_id (int | Unset):
            allow_mark_as_paid (bool | Unset):
            skip_unpaid_prepaid (bool | Unset):
            vendor_id (int | None | Unset): Vendor ID of the authenticated user.
            b2b_channels (list[str] | Unset):
            allow_marketplace_list (list[str] | Unset):
            is_b2b_channel (int | Unset):
            allow_e_invoice (int | Unset):
            allow_rocketbox (int | Unset):
            allow_dropship (int | Unset):
            acms (int | Unset):
            acas (int | Unset):
            use_external_invoice_details (int | Unset):
     """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    status: ListChannelsResponse200DataItemStatus | Unset = UNSET
    connection_response: ListChannelsResponse200DataItemConnectionResponseType1 | None | str | Unset = UNSET
    channel_updated_at: str | Unset = UNSET
    status_code: int | Unset = UNSET
    settings: ListChannelsResponse200DataItemSettings | Unset = UNSET
    auth: list[str] | ListChannelsResponse200DataItemAuthType0 | Unset = UNSET
    connection: int | Unset = UNSET
    orders_sync: int | Unset = UNSET
    inventory_sync: int | Unset = UNSET
    catalog_sync: int | Unset = UNSET
    orders_synced_on: str | Unset = UNSET
    inventory_synced_on: str | Unset = UNSET
    base_channel_code: str | Unset = UNSET
    base_channel: ListChannelsResponse200DataItemBaseChannel | Unset = UNSET
    catalog_synced_on: str | Unset = UNSET
    order_status_mapper: list[str] | ListChannelsResponse200DataItemOrderStatusMapperType1 | str | Unset = UNSET
    payment_status_mapper: list[str] | ListChannelsResponse200DataItemPaymentStatusMapperType1 | str | Unset = UNSET
    brand_name: str | Unset = UNSET
    brand_logo: str | Unset = UNSET
    store_name: str | Unset = UNSET
    brand_id: int | Unset = UNSET
    allow_mark_as_paid: bool | Unset = UNSET
    skip_unpaid_prepaid: bool | Unset = UNSET
    vendor_id: int | None | Unset = UNSET
    b2b_channels: list[str] | Unset = UNSET
    allow_marketplace_list: list[str] | Unset = UNSET
    is_b2b_channel: int | Unset = UNSET
    allow_e_invoice: int | Unset = UNSET
    allow_rocketbox: int | Unset = UNSET
    allow_dropship: int | Unset = UNSET
    acms: int | Unset = UNSET
    acas: int | Unset = UNSET
    use_external_invoice_details: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_channels_response_200_data_item_auth_type_0 import ListChannelsResponse200DataItemAuthType0 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_base_channel import ListChannelsResponse200DataItemBaseChannel # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_connection_response_type_1 import ListChannelsResponse200DataItemConnectionResponseType1 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_order_status_mapper_type_1 import ListChannelsResponse200DataItemOrderStatusMapperType1 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_payment_status_mapper_type_1 import ListChannelsResponse200DataItemPaymentStatusMapperType1 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_settings import ListChannelsResponse200DataItemSettings # noqa: PLC0415
        id = self.id

        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        connection_response: dict[str, Any] | None | str | Unset
        if isinstance(self.connection_response, Unset):
            connection_response = UNSET
        elif isinstance(self.connection_response, ListChannelsResponse200DataItemConnectionResponseType1):
            connection_response = self.connection_response.to_dict()
        else:
            connection_response = self.connection_response

        channel_updated_at = self.channel_updated_at

        status_code = self.status_code

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        auth: dict[str, Any] | list[str] | Unset
        if isinstance(self.auth, Unset):
            auth = UNSET
        elif isinstance(self.auth, ListChannelsResponse200DataItemAuthType0):
            auth = self.auth.to_dict()
        else:
            auth = self.auth




        connection = self.connection

        orders_sync = self.orders_sync

        inventory_sync = self.inventory_sync

        catalog_sync = self.catalog_sync

        orders_synced_on = self.orders_synced_on

        inventory_synced_on = self.inventory_synced_on

        base_channel_code = self.base_channel_code

        base_channel: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_channel, Unset):
            base_channel = self.base_channel.to_dict()

        catalog_synced_on = self.catalog_synced_on

        order_status_mapper: dict[str, Any] | list[str] | str | Unset
        if isinstance(self.order_status_mapper, Unset):
            order_status_mapper = UNSET
        elif isinstance(self.order_status_mapper, ListChannelsResponse200DataItemOrderStatusMapperType1):
            order_status_mapper = self.order_status_mapper.to_dict()
        elif isinstance(self.order_status_mapper, list):
            order_status_mapper = self.order_status_mapper


        else:
            order_status_mapper = self.order_status_mapper

        payment_status_mapper: dict[str, Any] | list[str] | str | Unset
        if isinstance(self.payment_status_mapper, Unset):
            payment_status_mapper = UNSET
        elif isinstance(self.payment_status_mapper, ListChannelsResponse200DataItemPaymentStatusMapperType1):
            payment_status_mapper = self.payment_status_mapper.to_dict()
        elif isinstance(self.payment_status_mapper, list):
            payment_status_mapper = self.payment_status_mapper


        else:
            payment_status_mapper = self.payment_status_mapper

        brand_name = self.brand_name

        brand_logo = self.brand_logo

        store_name = self.store_name

        brand_id = self.brand_id

        allow_mark_as_paid = self.allow_mark_as_paid

        skip_unpaid_prepaid = self.skip_unpaid_prepaid

        vendor_id: int | None | Unset
        if isinstance(self.vendor_id, Unset):
            vendor_id = UNSET
        else:
            vendor_id = self.vendor_id

        b2b_channels: list[str] | Unset = UNSET
        if not isinstance(self.b2b_channels, Unset):
            b2b_channels = self.b2b_channels



        allow_marketplace_list: list[str] | Unset = UNSET
        if not isinstance(self.allow_marketplace_list, Unset):
            allow_marketplace_list = self.allow_marketplace_list



        is_b2b_channel = self.is_b2b_channel

        allow_e_invoice = self.allow_e_invoice

        allow_rocketbox = self.allow_rocketbox

        allow_dropship = self.allow_dropship

        acms = self.acms

        acas = self.acas

        use_external_invoice_details = self.use_external_invoice_details


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if connection_response is not UNSET:
            field_dict["connection_response"] = connection_response
        if channel_updated_at is not UNSET:
            field_dict["channel_updated_at"] = channel_updated_at
        if status_code is not UNSET:
            field_dict["status_code"] = status_code
        if settings is not UNSET:
            field_dict["settings"] = settings
        if auth is not UNSET:
            field_dict["auth"] = auth
        if connection is not UNSET:
            field_dict["connection"] = connection
        if orders_sync is not UNSET:
            field_dict["orders_sync"] = orders_sync
        if inventory_sync is not UNSET:
            field_dict["inventory_sync"] = inventory_sync
        if catalog_sync is not UNSET:
            field_dict["catalog_sync"] = catalog_sync
        if orders_synced_on is not UNSET:
            field_dict["orders_synced_on"] = orders_synced_on
        if inventory_synced_on is not UNSET:
            field_dict["inventory_synced_on"] = inventory_synced_on
        if base_channel_code is not UNSET:
            field_dict["base_channel_code"] = base_channel_code
        if base_channel is not UNSET:
            field_dict["base_channel"] = base_channel
        if catalog_synced_on is not UNSET:
            field_dict["catalog_synced_on"] = catalog_synced_on
        if order_status_mapper is not UNSET:
            field_dict["order_status_mapper"] = order_status_mapper
        if payment_status_mapper is not UNSET:
            field_dict["payment_status_mapper"] = payment_status_mapper
        if brand_name is not UNSET:
            field_dict["brand_name"] = brand_name
        if brand_logo is not UNSET:
            field_dict["brand_logo"] = brand_logo
        if store_name is not UNSET:
            field_dict["store_name"] = store_name
        if brand_id is not UNSET:
            field_dict["brand_id"] = brand_id
        if allow_mark_as_paid is not UNSET:
            field_dict["allow_mark_as_paid"] = allow_mark_as_paid
        if skip_unpaid_prepaid is not UNSET:
            field_dict["skip_unpaid_prepaid"] = skip_unpaid_prepaid
        if vendor_id is not UNSET:
            field_dict["vendor_id"] = vendor_id
        if b2b_channels is not UNSET:
            field_dict["b2b_channels"] = b2b_channels
        if allow_marketplace_list is not UNSET:
            field_dict["allow_marketplace_list"] = allow_marketplace_list
        if is_b2b_channel is not UNSET:
            field_dict["is_b2b_channel"] = is_b2b_channel
        if allow_e_invoice is not UNSET:
            field_dict["allow_e_invoice"] = allow_e_invoice
        if allow_rocketbox is not UNSET:
            field_dict["allow_rocketbox"] = allow_rocketbox
        if allow_dropship is not UNSET:
            field_dict["allow_dropship"] = allow_dropship
        if acms is not UNSET:
            field_dict["acms"] = acms
        if acas is not UNSET:
            field_dict["acas"] = acas
        if use_external_invoice_details is not UNSET:
            field_dict["use_external_invoice_details"] = use_external_invoice_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_channels_response_200_data_item_auth_type_0 import ListChannelsResponse200DataItemAuthType0 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_base_channel import ListChannelsResponse200DataItemBaseChannel # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_connection_response_type_1 import ListChannelsResponse200DataItemConnectionResponseType1 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_order_status_mapper_type_1 import ListChannelsResponse200DataItemOrderStatusMapperType1 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_payment_status_mapper_type_1 import ListChannelsResponse200DataItemPaymentStatusMapperType1 # noqa: PLC0415
        from ..models.list_channels_response_200_data_item_settings import ListChannelsResponse200DataItemSettings # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: ListChannelsResponse200DataItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_list_channels_response_200_data_item_status(_status)




        def _parse_connection_response(data: object) -> ListChannelsResponse200DataItemConnectionResponseType1 | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                connection_response_type_1 = ListChannelsResponse200DataItemConnectionResponseType1.from_dict(data)



                return connection_response_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListChannelsResponse200DataItemConnectionResponseType1 | None | str | Unset, data)

        connection_response = _parse_connection_response(d.pop("connection_response", UNSET))


        channel_updated_at = d.pop("channel_updated_at", UNSET)

        status_code = d.pop("status_code", UNSET)

        _settings = d.pop("settings", UNSET)
        settings: ListChannelsResponse200DataItemSettings | Unset
        if isinstance(_settings,  Unset):
            settings = UNSET
        else:
            settings = ListChannelsResponse200DataItemSettings.from_dict(_settings)




        def _parse_auth(data: object) -> list[str] | ListChannelsResponse200DataItemAuthType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                auth_type_0 = ListChannelsResponse200DataItemAuthType0.from_dict(data)



                return auth_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            auth_type_1 = cast(list[str], data)

            return auth_type_1

        auth = _parse_auth(d.pop("auth", UNSET))


        connection = d.pop("connection", UNSET)

        orders_sync = d.pop("orders_sync", UNSET)

        inventory_sync = d.pop("inventory_sync", UNSET)

        catalog_sync = d.pop("catalog_sync", UNSET)

        orders_synced_on = d.pop("orders_synced_on", UNSET)

        inventory_synced_on = d.pop("inventory_synced_on", UNSET)

        base_channel_code = d.pop("base_channel_code", UNSET)

        _base_channel = d.pop("base_channel", UNSET)
        base_channel: ListChannelsResponse200DataItemBaseChannel | Unset
        if isinstance(_base_channel,  Unset):
            base_channel = UNSET
        else:
            base_channel = ListChannelsResponse200DataItemBaseChannel.from_dict(_base_channel)




        catalog_synced_on = d.pop("catalog_synced_on", UNSET)

        def _parse_order_status_mapper(data: object) -> list[str] | ListChannelsResponse200DataItemOrderStatusMapperType1 | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                order_status_mapper_type_1 = ListChannelsResponse200DataItemOrderStatusMapperType1.from_dict(data)



                return order_status_mapper_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                order_status_mapper_type_2 = cast(list[str], data)

                return order_status_mapper_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | ListChannelsResponse200DataItemOrderStatusMapperType1 | str | Unset, data)

        order_status_mapper = _parse_order_status_mapper(d.pop("order_status_mapper", UNSET))


        def _parse_payment_status_mapper(data: object) -> list[str] | ListChannelsResponse200DataItemPaymentStatusMapperType1 | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_status_mapper_type_1 = ListChannelsResponse200DataItemPaymentStatusMapperType1.from_dict(data)



                return payment_status_mapper_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                payment_status_mapper_type_2 = cast(list[str], data)

                return payment_status_mapper_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | ListChannelsResponse200DataItemPaymentStatusMapperType1 | str | Unset, data)

        payment_status_mapper = _parse_payment_status_mapper(d.pop("payment_status_mapper", UNSET))


        brand_name = d.pop("brand_name", UNSET)

        brand_logo = d.pop("brand_logo", UNSET)

        store_name = d.pop("store_name", UNSET)

        brand_id = d.pop("brand_id", UNSET)

        allow_mark_as_paid = d.pop("allow_mark_as_paid", UNSET)

        skip_unpaid_prepaid = d.pop("skip_unpaid_prepaid", UNSET)

        def _parse_vendor_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        vendor_id = _parse_vendor_id(d.pop("vendor_id", UNSET))


        b2b_channels = cast(list[str], d.pop("b2b_channels", UNSET))


        allow_marketplace_list = cast(list[str], d.pop("allow_marketplace_list", UNSET))


        is_b2b_channel = d.pop("is_b2b_channel", UNSET)

        allow_e_invoice = d.pop("allow_e_invoice", UNSET)

        allow_rocketbox = d.pop("allow_rocketbox", UNSET)

        allow_dropship = d.pop("allow_dropship", UNSET)

        acms = d.pop("acms", UNSET)

        acas = d.pop("acas", UNSET)

        use_external_invoice_details = d.pop("use_external_invoice_details", UNSET)

        list_channels_response_200_data_item = cls(
            id=id,
            name=name,
            status=status,
            connection_response=connection_response,
            channel_updated_at=channel_updated_at,
            status_code=status_code,
            settings=settings,
            auth=auth,
            connection=connection,
            orders_sync=orders_sync,
            inventory_sync=inventory_sync,
            catalog_sync=catalog_sync,
            orders_synced_on=orders_synced_on,
            inventory_synced_on=inventory_synced_on,
            base_channel_code=base_channel_code,
            base_channel=base_channel,
            catalog_synced_on=catalog_synced_on,
            order_status_mapper=order_status_mapper,
            payment_status_mapper=payment_status_mapper,
            brand_name=brand_name,
            brand_logo=brand_logo,
            store_name=store_name,
            brand_id=brand_id,
            allow_mark_as_paid=allow_mark_as_paid,
            skip_unpaid_prepaid=skip_unpaid_prepaid,
            vendor_id=vendor_id,
            b2b_channels=b2b_channels,
            allow_marketplace_list=allow_marketplace_list,
            is_b2b_channel=is_b2b_channel,
            allow_e_invoice=allow_e_invoice,
            allow_rocketbox=allow_rocketbox,
            allow_dropship=allow_dropship,
            acms=acms,
            acas=acas,
            use_external_invoice_details=use_external_invoice_details,
        )


        list_channels_response_200_data_item.additional_properties = d
        return list_channels_response_200_data_item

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
