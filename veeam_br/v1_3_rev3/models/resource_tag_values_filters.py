from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_resource_tag_values_order_column import EResourceTagValuesOrderColumn
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTagValuesFilters")


@_attrs_define
class ResourceTagValuesFilters:
    """Filters for tag values.

    Attributes:
        key_filter (str): Filters by exact definition key (case-insensitive).
        skip (int | Unset): Number of tag values to skip.
        limit (int | Unset): Maximum number of tag values to return. Default: 200.
        order_column (EResourceTagValuesOrderColumn | Unset): Sorts tag values by one of the tag value parameters.
        order_asc (bool | Unset): If `true`, sorts tag values in ascending order by the `orderColumn` parameter.
            Default: True.
        value_filter (str | Unset): Filters values that start with this prefix (case-insensitive).
    """

    key_filter: str
    skip: int | Unset = UNSET
    limit: int | Unset = 200
    order_column: EResourceTagValuesOrderColumn | Unset = UNSET
    order_asc: bool | Unset = True
    value_filter: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key_filter = self.key_filter

        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        value_filter = self.value_filter

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "keyFilter": key_filter,
            }
        )
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_column is not UNSET:
            field_dict["orderColumn"] = order_column
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if value_filter is not UNSET:
            field_dict["valueFilter"] = value_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key_filter = d.pop("keyFilter")

        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EResourceTagValuesOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EResourceTagValuesOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        value_filter = d.pop("valueFilter", UNSET)

        resource_tag_values_filters = cls(
            key_filter=key_filter,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            value_filter=value_filter,
        )

        resource_tag_values_filters.additional_properties = d
        return resource_tag_values_filters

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
