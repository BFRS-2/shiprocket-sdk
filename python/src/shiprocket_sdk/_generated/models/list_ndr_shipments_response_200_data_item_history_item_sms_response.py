from typing import Literal

ListNdrShipmentsResponse200DataItemHistoryItemSmsResponse = Literal['No Response', 'Re-attempt', 'RTO']

LIST_NDR_SHIPMENTS_RESPONSE_200_DATA_ITEM_HISTORY_ITEM_SMS_RESPONSE_VALUES: set[ListNdrShipmentsResponse200DataItemHistoryItemSmsResponse] = { 'No Response', 'Re-attempt', 'RTO',  }

def check_list_ndr_shipments_response_200_data_item_history_item_sms_response(value: str) -> ListNdrShipmentsResponse200DataItemHistoryItemSmsResponse:
    if value in LIST_NDR_SHIPMENTS_RESPONSE_200_DATA_ITEM_HISTORY_ITEM_SMS_RESPONSE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NDR_SHIPMENTS_RESPONSE_200_DATA_ITEM_HISTORY_ITEM_SMS_RESPONSE_VALUES!r}")
