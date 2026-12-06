from typing import Literal

ListCouriersResponse200CourierDataItemRealtimeTracking = Literal['MIS', 'Real Time']

LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_REALTIME_TRACKING_VALUES: set[ListCouriersResponse200CourierDataItemRealtimeTracking] = { 'MIS', 'Real Time',  }

def check_list_couriers_response_200_courier_data_item_realtime_tracking(value: str) -> ListCouriersResponse200CourierDataItemRealtimeTracking:
    if value in LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_REALTIME_TRACKING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_REALTIME_TRACKING_VALUES!r}")
