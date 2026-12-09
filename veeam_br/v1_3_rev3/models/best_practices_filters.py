from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_best_practice_group import EBestPracticeGroup
from ..models.e_best_practice_status import EBestPracticeStatus
from ..models.e_best_practice_type import EBestPracticeType
from ..models.e_best_practices_filters_order_column import (
    EBestPracticesFiltersOrderColumn,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="BestPracticesFilters")


@_attrs_define
class BestPracticesFilters:
    """Filters for best practices.

    Attributes:
        skip (int | Unset): Number of best practices to skip.
        limit (int | Unset): Maximum number of best practices to return.
        order_column (EBestPracticesFiltersOrderColumn | Unset): Sorts best practices by one of the best practice
            parameters.
        order_asc (bool | Unset): If `true`, sorts best practices in ascending order by the `orderColumn` parameter.
        name_filter (str | Unset): Filters best practices by the `nameFilter` pattern. The pattern can match the best
            practice name. To substitute one or more characters, use the asterisk (*) character at the beginning, at the end
            or both.
        status_filter (list[EBestPracticeStatus] | Unset): Filters best practices by status.
        type_filter (list[EBestPracticeType] | Unset): Filters best practices by type.
        group_filter (list[EBestPracticeGroup] | Unset): Filters best practices by group.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: EBestPracticesFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    status_filter: list[EBestPracticeStatus] | Unset = UNSET
    type_filter: list[EBestPracticeType] | Unset = UNSET
    group_filter: list[EBestPracticeGroup] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        name_filter = self.name_filter

        status_filter: list[str] | Unset = UNSET
        if not isinstance(self.status_filter, Unset):
            status_filter = []
            for status_filter_item_data in self.status_filter:
                status_filter_item = status_filter_item_data.value
                status_filter.append(status_filter_item)

        type_filter: list[str] | Unset = UNSET
        if not isinstance(self.type_filter, Unset):
            type_filter = []
            for type_filter_item_data in self.type_filter:
                type_filter_item = type_filter_item_data.value
                type_filter.append(type_filter_item)

        group_filter: list[str] | Unset = UNSET
        if not isinstance(self.group_filter, Unset):
            group_filter = []
            for group_filter_item_data in self.group_filter:
                group_filter_item = group_filter_item_data.value
                group_filter.append(group_filter_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_column is not UNSET:
            field_dict["orderColumn"] = order_column
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if name_filter is not UNSET:
            field_dict["nameFilter"] = name_filter
        if status_filter is not UNSET:
            field_dict["statusFilter"] = status_filter
        if type_filter is not UNSET:
            field_dict["typeFilter"] = type_filter
        if group_filter is not UNSET:
            field_dict["groupFilter"] = group_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EBestPracticesFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EBestPracticesFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        _status_filter = d.pop("statusFilter", UNSET)
        status_filter: list[EBestPracticeStatus] | Unset = UNSET
        if _status_filter is not UNSET:
            status_filter = []
            for status_filter_item_data in _status_filter:
                status_filter_item = EBestPracticeStatus(status_filter_item_data)

                status_filter.append(status_filter_item)

        _type_filter = d.pop("typeFilter", UNSET)
        type_filter: list[EBestPracticeType] | Unset = UNSET
        if _type_filter is not UNSET:
            type_filter = []
            for type_filter_item_data in _type_filter:
                type_filter_item = EBestPracticeType(type_filter_item_data)

                type_filter.append(type_filter_item)

        _group_filter = d.pop("groupFilter", UNSET)
        group_filter: list[EBestPracticeGroup] | Unset = UNSET
        if _group_filter is not UNSET:
            group_filter = []
            for group_filter_item_data in _group_filter:
                group_filter_item = EBestPracticeGroup(group_filter_item_data)

                group_filter.append(group_filter_item)

        best_practices_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            status_filter=status_filter,
            type_filter=type_filter,
            group_filter=group_filter,
        )

        best_practices_filters.additional_properties = d
        return best_practices_filters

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
