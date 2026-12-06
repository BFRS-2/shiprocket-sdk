from typing import Literal

ListCouriersResponse200CourierDataItemCallBeforeDelivery = Literal['Available', 'Not Available']

LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_CALL_BEFORE_DELIVERY_VALUES: set[ListCouriersResponse200CourierDataItemCallBeforeDelivery] = { 'Available', 'Not Available',  }

def check_list_couriers_response_200_courier_data_item_call_before_delivery(value: str) -> ListCouriersResponse200CourierDataItemCallBeforeDelivery:
    if value in LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_CALL_BEFORE_DELIVERY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_CALL_BEFORE_DELIVERY_VALUES!r}")
