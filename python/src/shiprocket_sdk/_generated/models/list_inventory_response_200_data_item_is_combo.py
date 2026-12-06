from typing import Literal

ListInventoryResponse200DataItemIsCombo = Literal[0, 1]

LIST_INVENTORY_RESPONSE_200_DATA_ITEM_IS_COMBO_VALUES: set[ListInventoryResponse200DataItemIsCombo] = { 0, 1,  }

def check_list_inventory_response_200_data_item_is_combo(value: int) -> ListInventoryResponse200DataItemIsCombo:
    if value in LIST_INVENTORY_RESPONSE_200_DATA_ITEM_IS_COMBO_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_INVENTORY_RESPONSE_200_DATA_ITEM_IS_COMBO_VALUES!r}")
