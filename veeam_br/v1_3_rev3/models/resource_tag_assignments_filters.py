from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_resource_tag_assignments_order_column import (
    EResourceTagAssignmentsOrderColumn,
)
from ..models.e_resource_tag_entity_type import EResourceTagEntityType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTagAssignmentsFilters")


@_attrs_define
class ResourceTagAssignmentsFilters:
    """Filters for tag assignments.

    Attributes:
        skip (int | Unset): Number of assignments to skip.
        limit (int | Unset): Maximum number of assignments to return. Default: 200.
        order_column (EResourceTagAssignmentsOrderColumn | Unset): Sorts assignments by one of the assignment
            parameters.
        order_asc (bool | Unset): If `true`, sorts assignments in ascending order by the `orderColumn` parameter.
            Default: True.
        entity_type_filter (EResourceTagEntityType | Unset): Type of the tagged entity.
        entity_name_filter (str | Unset): Filters matching entities whose display name starts with this prefix (case-
            insensitive).
    """

    skip: int | Unset = UNSET
    limit: int | Unset = 200
    order_column: EResourceTagAssignmentsOrderColumn | Unset = UNSET
    order_asc: bool | Unset = True
    entity_type_filter: EResourceTagEntityType | Unset = UNSET
    entity_name_filter: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        entity_type_filter: str | Unset = UNSET
        if not isinstance(self.entity_type_filter, Unset):
            entity_type_filter = self.entity_type_filter.value

        entity_name_filter = self.entity_name_filter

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
        if entity_type_filter is not UNSET:
            field_dict["entityTypeFilter"] = entity_type_filter
        if entity_name_filter is not UNSET:
            field_dict["entityNameFilter"] = entity_name_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EResourceTagAssignmentsOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EResourceTagAssignmentsOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        _entity_type_filter = d.pop("entityTypeFilter", UNSET)
        entity_type_filter: EResourceTagEntityType | Unset
        if isinstance(_entity_type_filter, Unset):
            entity_type_filter = UNSET
        else:
            entity_type_filter = EResourceTagEntityType(_entity_type_filter)

        entity_name_filter = d.pop("entityNameFilter", UNSET)

        resource_tag_assignments_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            entity_type_filter=entity_type_filter,
            entity_name_filter=entity_name_filter,
        )

        resource_tag_assignments_filters.additional_properties = d
        return resource_tag_assignments_filters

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
