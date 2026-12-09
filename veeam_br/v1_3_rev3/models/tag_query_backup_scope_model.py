from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resource_tag_condition import ResourceTagCondition


T = TypeVar("T", bound="TagQueryBackupScopeModel")


@_attrs_define
class TagQueryBackupScopeModel:
    """Tag query.

    Attributes:
        id (UUID): Tag query ID.
        name (str | Unset): Tag query name.
        conditions (list[ResourceTagCondition] | Unset): Array of tag query conditions.
    """

    id: UUID
    name: str | Unset = UNSET
    conditions: list[ResourceTagCondition] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if conditions is not UNSET:
            field_dict["conditions"] = conditions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resource_tag_condition import ResourceTagCondition

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name", UNSET)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[ResourceTagCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = ResourceTagCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        tag_query_backup_scope_model = cls(
            id=id,
            name=name,
            conditions=conditions,
        )

        tag_query_backup_scope_model.additional_properties = d
        return tag_query_backup_scope_model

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
