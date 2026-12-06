from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetAccountStatementResponse200DataItem")



@_attrs_define
class GetAccountStatementResponse200DataItem:
    """ 
        Attributes:
            transaction_id (str | Unset): Placeholder; always empty string.
            order_id (str | Unset): Placeholder; always empty string.
            channel_order_id (str | Unset): Placeholder; always empty string.
            awb_code (str | Unset): Placeholder; always empty string.
            return_awb_code (None | str | Unset): Placeholder; always null.
            applied_weight (str | Unset): Placeholder; always empty string.
            charged_weight (str | Unset): Placeholder; always empty string.
            billed_weight (str | Unset): Placeholder; always empty string.
            action (str | Unset): Placeholder; always empty string.
            charge (str | Unset): Placeholder; always empty string.
            description (str | Unset): Row label; always the literal 'Wallet Balance'.
            debit_amount (str | Unset): Placeholder; always empty string.
            credit_amount (str | Unset): Placeholder; always empty string.
            balance_amount (str | Unset): Your available wallet balance, as a string.
            balance_weight (float | Unset): Placeholder; always 0.00.
            volumetric_weight (str | Unset): Placeholder; always empty string.
            entered_weight (str | Unset): Placeholder; always empty string.
            created_at (str | Unset): Placeholder; always empty string.
            can_ship (bool | Unset): True when your available balance covers the required balance; on accounts with a
                shipping limit, true while the amount used stays within that limit.
     """

    transaction_id: str | Unset = UNSET
    order_id: str | Unset = UNSET
    channel_order_id: str | Unset = UNSET
    awb_code: str | Unset = UNSET
    return_awb_code: None | str | Unset = UNSET
    applied_weight: str | Unset = UNSET
    charged_weight: str | Unset = UNSET
    billed_weight: str | Unset = UNSET
    action: str | Unset = UNSET
    charge: str | Unset = UNSET
    description: str | Unset = UNSET
    debit_amount: str | Unset = UNSET
    credit_amount: str | Unset = UNSET
    balance_amount: str | Unset = UNSET
    balance_weight: float | Unset = UNSET
    volumetric_weight: str | Unset = UNSET
    entered_weight: str | Unset = UNSET
    created_at: str | Unset = UNSET
    can_ship: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        transaction_id = self.transaction_id

        order_id = self.order_id

        channel_order_id = self.channel_order_id

        awb_code = self.awb_code

        return_awb_code: None | str | Unset
        if isinstance(self.return_awb_code, Unset):
            return_awb_code = UNSET
        else:
            return_awb_code = self.return_awb_code

        applied_weight = self.applied_weight

        charged_weight = self.charged_weight

        billed_weight = self.billed_weight

        action = self.action

        charge = self.charge

        description = self.description

        debit_amount = self.debit_amount

        credit_amount = self.credit_amount

        balance_amount = self.balance_amount

        balance_weight = self.balance_weight

        volumetric_weight = self.volumetric_weight

        entered_weight = self.entered_weight

        created_at = self.created_at

        can_ship = self.can_ship


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if transaction_id is not UNSET:
            field_dict["transaction_id"] = transaction_id
        if order_id is not UNSET:
            field_dict["order_id"] = order_id
        if channel_order_id is not UNSET:
            field_dict["channel_order_id"] = channel_order_id
        if awb_code is not UNSET:
            field_dict["awb_code"] = awb_code
        if return_awb_code is not UNSET:
            field_dict["return_awb_code"] = return_awb_code
        if applied_weight is not UNSET:
            field_dict["applied_weight"] = applied_weight
        if charged_weight is not UNSET:
            field_dict["charged_weight"] = charged_weight
        if billed_weight is not UNSET:
            field_dict["billed_weight"] = billed_weight
        if action is not UNSET:
            field_dict["action"] = action
        if charge is not UNSET:
            field_dict["charge"] = charge
        if description is not UNSET:
            field_dict["description"] = description
        if debit_amount is not UNSET:
            field_dict["debit_amount"] = debit_amount
        if credit_amount is not UNSET:
            field_dict["credit_amount"] = credit_amount
        if balance_amount is not UNSET:
            field_dict["balance_amount"] = balance_amount
        if balance_weight is not UNSET:
            field_dict["balance_weight"] = balance_weight
        if volumetric_weight is not UNSET:
            field_dict["volumetric_weight"] = volumetric_weight
        if entered_weight is not UNSET:
            field_dict["entered_weight"] = entered_weight
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if can_ship is not UNSET:
            field_dict["can_ship"] = can_ship

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        transaction_id = d.pop("transaction_id", UNSET)

        order_id = d.pop("order_id", UNSET)

        channel_order_id = d.pop("channel_order_id", UNSET)

        awb_code = d.pop("awb_code", UNSET)

        def _parse_return_awb_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        return_awb_code = _parse_return_awb_code(d.pop("return_awb_code", UNSET))


        applied_weight = d.pop("applied_weight", UNSET)

        charged_weight = d.pop("charged_weight", UNSET)

        billed_weight = d.pop("billed_weight", UNSET)

        action = d.pop("action", UNSET)

        charge = d.pop("charge", UNSET)

        description = d.pop("description", UNSET)

        debit_amount = d.pop("debit_amount", UNSET)

        credit_amount = d.pop("credit_amount", UNSET)

        balance_amount = d.pop("balance_amount", UNSET)

        balance_weight = d.pop("balance_weight", UNSET)

        volumetric_weight = d.pop("volumetric_weight", UNSET)

        entered_weight = d.pop("entered_weight", UNSET)

        created_at = d.pop("created_at", UNSET)

        can_ship = d.pop("can_ship", UNSET)

        get_account_statement_response_200_data_item = cls(
            transaction_id=transaction_id,
            order_id=order_id,
            channel_order_id=channel_order_id,
            awb_code=awb_code,
            return_awb_code=return_awb_code,
            applied_weight=applied_weight,
            charged_weight=charged_weight,
            billed_weight=billed_weight,
            action=action,
            charge=charge,
            description=description,
            debit_amount=debit_amount,
            credit_amount=credit_amount,
            balance_amount=balance_amount,
            balance_weight=balance_weight,
            volumetric_weight=volumetric_weight,
            entered_weight=entered_weight,
            created_at=created_at,
            can_ship=can_ship,
        )


        get_account_statement_response_200_data_item.additional_properties = d
        return get_account_statement_response_200_data_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
