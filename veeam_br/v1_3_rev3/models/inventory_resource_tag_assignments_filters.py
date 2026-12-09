from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_platform_type import EInventoryPlatformType
from ..types import UNSET, Unset

T = TypeVar("T", bound="InventoryResourceTagAssignmentsFilters")


@_attrs_define
class InventoryResourceTagAssignmentsFilters:
    """Filters for inventory tag assignments.

    Attributes:
        skip (int | Unset): Number of inventory objects to skip.
        limit (int | Unset): Maximum number of inventory objects to return. Default: 200.
        platform_filter (EInventoryPlatformType | Unset): Platform type of inventory object.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = 200
    platform_filter: EInventoryPlatformType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        platform_filter: str | Unset = UNSET
        if not isinstance(self.platform_filter, Unset):
            platform_filter = self.platform_filter.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if platform_filter is not UNSET:
            field_dict["platformFilter"] = platform_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _platform_filter = d.pop("platformFilter", UNSET)
        platform_filter: EInventoryPlatformType | Unset
        if isinstance(_platform_filter, Unset):
            platform_filter = UNSET
        else:
            platform_filter = EInventoryPlatformType(_platform_filter)

        inventory_resource_tag_assignments_filters = cls(
            skip=skip,
            limit=limit,
            platform_filter=platform_filter,
        )

        inventory_resource_tag_assignments_filters.additional_properties = d
        return inventory_resource_tag_assignments_filters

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
