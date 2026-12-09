from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_restore_options_filters_order_column import (
    ERestoreOptionsFiltersOrderColumn,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RestoreOptionsFilters")


@_attrs_define
class RestoreOptionsFilters:
    """Filters for restore options.

    Attributes:
        skip (int | Unset): Number of restore options to skip.
        limit (int | Unset): Maximum number of restore options to return.
        order_column (ERestoreOptionsFiltersOrderColumn | Unset): Sorts restore options by one of the restore option
            parameters.
        order_asc (bool | Unset): If `true`, sorts restore options in ascending order by the `orderColumn` parameter.
        code_filter (str | Unset): Filters restore options by the `codeFilter` pattern.
        name_filter (str | Unset): Filters restore options by the `nameFilter` pattern.
        group_filter (str | Unset): Filters restore options by the `groupFilter` pattern.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: ERestoreOptionsFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    code_filter: str | Unset = UNSET
    name_filter: str | Unset = UNSET
    group_filter: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        code_filter = self.code_filter

        name_filter = self.name_filter

        group_filter = self.group_filter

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
        if code_filter is not UNSET:
            field_dict["codeFilter"] = code_filter
        if name_filter is not UNSET:
            field_dict["nameFilter"] = name_filter
        if group_filter is not UNSET:
            field_dict["groupFilter"] = group_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: ERestoreOptionsFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = ERestoreOptionsFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        code_filter = d.pop("codeFilter", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        group_filter = d.pop("groupFilter", UNSET)

        restore_options_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            code_filter=code_filter,
            name_filter=name_filter,
            group_filter=group_filter,
        )

        restore_options_filters.additional_properties = d
        return restore_options_filters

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
