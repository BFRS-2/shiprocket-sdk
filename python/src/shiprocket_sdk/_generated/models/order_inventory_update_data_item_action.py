from typing import Literal

OrderInventoryUpdateDataItemAction = Literal['add']

ORDER_INVENTORY_UPDATE_DATA_ITEM_ACTION_VALUES: set[OrderInventoryUpdateDataItemAction] = { 'add',  }

def check_order_inventory_update_data_item_action(value: str) -> OrderInventoryUpdateDataItemAction:
    if value in ORDER_INVENTORY_UPDATE_DATA_ITEM_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_INVENTORY_UPDATE_DATA_ITEM_ACTION_VALUES!r}")
