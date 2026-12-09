from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTagDefinitionsFilters")


@_attrs_define
class ResourceTagDefinitionsFilters:
    """Filters for tag definitions.

    Attributes:
        skip (int | Unset): Number of tag definitions to skip.
        limit (int | Unset): Maximum number of tag definitions to return. Default: 200.
        order_asc (bool | Unset): If `true`, sorts tag definitions by key in ascending order. Default: True.
        key_filter (str | Unset): Filters definitions whose key starts with this prefix (case-insensitive).
    """

    skip: int | Unset = UNSET
    limit: int | Unset = 200
    order_asc: bool | Unset = True
    key_filter: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_asc = self.order_asc

        key_filter = self.key_filter

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if key_filter is not UNSET:
            field_dict["keyFilter"] = key_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        order_asc = d.pop("orderAsc", UNSET)

        key_filter = d.pop("keyFilter", UNSET)

        resource_tag_definitions_filters = cls(
            skip=skip,
            limit=limit,
            order_asc=order_asc,
            key_filter=key_filter,
        )

        resource_tag_definitions_filters.additional_properties = d
        return resource_tag_definitions_filters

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
