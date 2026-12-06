from typing import Literal

GetNdrShipmentResponse200DataItemHistoryItemSmsResponse = Literal['No Response', 'Re-attempt', 'RTO']

GET_NDR_SHIPMENT_RESPONSE_200_DATA_ITEM_HISTORY_ITEM_SMS_RESPONSE_VALUES: set[GetNdrShipmentResponse200DataItemHistoryItemSmsResponse] = { 'No Response', 'Re-attempt', 'RTO',  }

def check_get_ndr_shipment_response_200_data_item_history_item_sms_response(value: str) -> GetNdrShipmentResponse200DataItemHistoryItemSmsResponse:
    if value in GET_NDR_SHIPMENT_RESPONSE_200_DATA_ITEM_HISTORY_ITEM_SMS_RESPONSE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_NDR_SHIPMENT_RESPONSE_200_DATA_ITEM_HISTORY_ITEM_SMS_RESPONSE_VALUES!r}")
