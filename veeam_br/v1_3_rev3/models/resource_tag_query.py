from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.resource_tag_condition import ResourceTagCondition


T = TypeVar("T", bound="ResourceTagQuery")


@_attrs_define
class ResourceTagQuery:
    """Tag query. An object matches the query only if the object meets all conditions of the query. If the `conditions`
    array is empty, a `resourceTagQuery` filter does not filter objects, and the [Get Tag Assignments by
    Query](Resource-Tags#operation/GetResourceTagAssignments) request returns no entities.

        Attributes:
            conditions (list[ResourceTagCondition]): Array of tag conditions.
    """

    conditions: list[ResourceTagCondition]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        conditions = []
        for conditions_item_data in self.conditions:
            conditions_item = conditions_item_data.to_dict()
            conditions.append(conditions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "conditions": conditions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.resource_tag_condition import ResourceTagCondition

        d = dict(src_dict)
        conditions = []
        _conditions = d.pop("conditions")
        for conditions_item_data in _conditions:
            conditions_item = ResourceTagCondition.from_dict(conditions_item_data)

            conditions.append(conditions_item)

        resource_tag_query = cls(
            conditions=conditions,
        )

        resource_tag_query.additional_properties = d
        return resource_tag_query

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
