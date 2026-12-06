from typing import Literal

ListProductsResponse200DataItemStatus = Literal['ACTIVE', 'INACTIVE']

LIST_PRODUCTS_RESPONSE_200_DATA_ITEM_STATUS_VALUES: set[ListProductsResponse200DataItemStatus] = { 'ACTIVE', 'INACTIVE',  }

def check_list_products_response_200_data_item_status(value: str) -> ListProductsResponse200DataItemStatus:
    if value in LIST_PRODUCTS_RESPONSE_200_DATA_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PRODUCTS_RESPONSE_200_DATA_ITEM_STATUS_VALUES!r}")
