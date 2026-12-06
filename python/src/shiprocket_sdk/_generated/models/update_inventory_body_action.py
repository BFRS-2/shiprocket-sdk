from typing import Literal

UpdateInventoryBodyAction = Literal['add', 'remove', 'replace']

UPDATE_INVENTORY_BODY_ACTION_VALUES: set[UpdateInventoryBodyAction] = { 'add', 'remove', 'replace',  }

def check_update_inventory_body_action(value: str) -> UpdateInventoryBodyAction:
    if value in UPDATE_INVENTORY_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_INVENTORY_BODY_ACTION_VALUES!r}")
