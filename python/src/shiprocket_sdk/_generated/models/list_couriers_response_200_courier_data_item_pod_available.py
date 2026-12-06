from typing import Literal

ListCouriersResponse200CourierDataItemPodAvailable = Literal['Instant', 'On Request']

LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_POD_AVAILABLE_VALUES: set[ListCouriersResponse200CourierDataItemPodAvailable] = { 'Instant', 'On Request',  }

def check_list_couriers_response_200_courier_data_item_pod_available(value: str) -> ListCouriersResponse200CourierDataItemPodAvailable:
    if value in LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_POD_AVAILABLE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_POD_AVAILABLE_VALUES!r}")
