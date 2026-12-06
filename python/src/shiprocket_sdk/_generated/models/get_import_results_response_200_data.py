from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_import_results_response_200_data_status import check_get_import_results_response_200_data_status
from ..models.get_import_results_response_200_data_status import GetImportResultsResponse200DataStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetImportResultsResponse200Data")



@_attrs_define
class GetImportResultsResponse200Data:
    """ 
        Attributes:
            status (GetImportResultsResponse200DataStatus | Unset): Import processing status: '0' waiting for queue, '1'
                processing, '2' processed, '3' error reading file.
            message (str | Unset): Human-readable status message: 'Waiting for queue!', 'Processing', 'Processed', or 'Error
                in reading file data! Please check that the column names are same as that in the sample file provided.'
            added (int | Unset): Number of rows imported (only when status is '2').
            updated (int | Unset): Number of rows updated (only when status is '2').
            errors (int | Unset): Number of rows that errored (only when status is '2').
            total_orders_below_100 (int | Unset): Cached count of imported orders below value 100 for the user, cast to int
                (0 when cache miss; only when status is '2').
            total_orders_above_5000 (int | Unset): Cached count of imported orders above value 5000 for the user, cast to
                int (0 when cache miss; only when status is '2').
            combined_shipment_value_above_5000 (float | Unset): Cached combined shipment value above 5000 for this import,
                cast to float (0 when cache miss; only when status is '2').
     """

    status: GetImportResultsResponse200DataStatus | Unset = UNSET
    message: str | Unset = UNSET
    added: int | Unset = UNSET
    updated: int | Unset = UNSET
    errors: int | Unset = UNSET
    total_orders_below_100: int | Unset = UNSET
    total_orders_above_5000: int | Unset = UNSET
    combined_shipment_value_above_5000: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        message = self.message

        added = self.added

        updated = self.updated

        errors = self.errors

        total_orders_below_100 = self.total_orders_below_100

        total_orders_above_5000 = self.total_orders_above_5000

        combined_shipment_value_above_5000 = self.combined_shipment_value_above_5000


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if message is not UNSET:
            field_dict["message"] = message
        if added is not UNSET:
            field_dict["added"] = added
        if updated is not UNSET:
            field_dict["updated"] = updated
        if errors is not UNSET:
            field_dict["errors"] = errors
        if total_orders_below_100 is not UNSET:
            field_dict["total_orders_below_100"] = total_orders_below_100
        if total_orders_above_5000 is not UNSET:
            field_dict["total_orders_above_5000"] = total_orders_above_5000
        if combined_shipment_value_above_5000 is not UNSET:
            field_dict["combined_shipment_value_above_5000"] = combined_shipment_value_above_5000

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: GetImportResultsResponse200DataStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_get_import_results_response_200_data_status(_status)




        message = d.pop("message", UNSET)

        added = d.pop("added", UNSET)

        updated = d.pop("updated", UNSET)

        errors = d.pop("errors", UNSET)

        total_orders_below_100 = d.pop("total_orders_below_100", UNSET)

        total_orders_above_5000 = d.pop("total_orders_above_5000", UNSET)

        combined_shipment_value_above_5000 = d.pop("combined_shipment_value_above_5000", UNSET)

        get_import_results_response_200_data = cls(
            status=status,
            message=message,
            added=added,
            updated=updated,
            errors=errors,
            total_orders_below_100=total_orders_below_100,
            total_orders_above_5000=total_orders_above_5000,
            combined_shipment_value_above_5000=combined_shipment_value_above_5000,
        )


        get_import_results_response_200_data.additional_properties = d
        return get_import_results_response_200_data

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
