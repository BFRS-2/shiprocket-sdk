from typing import Literal

UpdateReturnOrderBodyActionItem = Literal['hsn_details', 'inter_details', 'marine_details', 'marine_documents', 'order_confirm', 'payment_method', 'pickup_address', 'product_details', 'product_imei', 'qc_details', 'refund_mode', 'return_pickup_address', 'shipping_address', 'shipping_address_2', 'shipping_city', 'shipping_country', 'shipping_customer_name', 'shipping_email', 'shipping_isd_code', 'shipping_phone', 'shipping_pincode', 'shipping_state']

UPDATE_RETURN_ORDER_BODY_ACTION_ITEM_VALUES: set[UpdateReturnOrderBodyActionItem] = { 'hsn_details', 'inter_details', 'marine_details', 'marine_documents', 'order_confirm', 'payment_method', 'pickup_address', 'product_details', 'product_imei', 'qc_details', 'refund_mode', 'return_pickup_address', 'shipping_address', 'shipping_address_2', 'shipping_city', 'shipping_country', 'shipping_customer_name', 'shipping_email', 'shipping_isd_code', 'shipping_phone', 'shipping_pincode', 'shipping_state',  }

def check_update_return_order_body_action_item(value: str) -> UpdateReturnOrderBodyActionItem:
    if value in UPDATE_RETURN_ORDER_BODY_ACTION_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RETURN_ORDER_BODY_ACTION_ITEM_VALUES!r}")
