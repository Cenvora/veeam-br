from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_resource_tag_source import EResourceTagSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTagValueModel")


@_attrs_define
class ResourceTagValueModel:
    """Tag value. The model also describes the tags assigned to entities.

    Attributes:
        id (UUID): Tag value ID.
        resource_tag_definition_id (UUID): Tag definition ID.
        key (str): Key of the tag definition.
        value (str): Tag value.
        is_system (bool): Value of the `isSystem` property of the tag definition. If `true`, the tag is a system tag.
        source (EResourceTagSource): Source of the tag.

            | Enum Value | Description |
            |---|---|
            | Direct | The tag is assigned to the entity directly. |
            | InheritFromParent | The entity inherits the tag from a parent object in the inventory. |
            | PropagatedFromJob | The tag is copied from the job that created the backup. |
            | PropagatedFromToken | The tag comes from the access token of the user who created the entity. Veeam Backup &
            Replication assigns the tag when the entity is created. |
        is_multivalue (bool | Unset): Value of the `isMultivalue` property of the tag definition. If `true`, an entity
            can have more than one value of this tag key.
        is_inheritable (bool | Unset): Value of the `isInheritable` property of the tag definition. If `true`, child
            objects in the inventory hierarchy inherit the tag.
    """

    id: UUID
    resource_tag_definition_id: UUID
    key: str
    value: str
    is_system: bool
    source: EResourceTagSource
    is_multivalue: bool | Unset = UNSET
    is_inheritable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        resource_tag_definition_id = str(self.resource_tag_definition_id)

        key = self.key

        value = self.value

        is_system = self.is_system

        source = self.source.value

        is_multivalue = self.is_multivalue

        is_inheritable = self.is_inheritable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "resourceTagDefinitionId": resource_tag_definition_id,
                "key": key,
                "value": value,
                "isSystem": is_system,
                "source": source,
            }
        )
        if is_multivalue is not UNSET:
            field_dict["isMultivalue"] = is_multivalue
        if is_inheritable is not UNSET:
            field_dict["isInheritable"] = is_inheritable

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        resource_tag_definition_id = UUID(d.pop("resourceTagDefinitionId"))

        key = d.pop("key")

        value = d.pop("value")

        is_system = d.pop("isSystem")

        source = EResourceTagSource(d.pop("source"))

        is_multivalue = d.pop("isMultivalue", UNSET)

        is_inheritable = d.pop("isInheritable", UNSET)

        resource_tag_value_model = cls(
            id=id,
            resource_tag_definition_id=resource_tag_definition_id,
            key=key,
            value=value,
            is_system=is_system,
            source=source,
            is_multivalue=is_multivalue,
            is_inheritable=is_inheritable,
        )

        resource_tag_value_model.additional_properties = d
        return resource_tag_value_model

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
