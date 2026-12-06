from typing import Literal

ListCouriersResponse200CourierDataItemDeliveryBoyContact = Literal['Available', 'Not Available']

LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_DELIVERY_BOY_CONTACT_VALUES: set[ListCouriersResponse200CourierDataItemDeliveryBoyContact] = { 'Available', 'Not Available',  }

def check_list_couriers_response_200_courier_data_item_delivery_boy_contact(value: str) -> ListCouriersResponse200CourierDataItemDeliveryBoyContact:
    if value in LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_DELIVERY_BOY_CONTACT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_COURIERS_RESPONSE_200_COURIER_DATA_ITEM_DELIVERY_BOY_CONTACT_VALUES!r}")
