from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ResourceTagDefinitionModel")


@_attrs_define
class ResourceTagDefinitionModel:
    """Tag definition.

    Attributes:
        id (UUID): Tag definition ID.
        key (str): Tag key. The key is unique and case-insensitive.
        is_system (bool): If `true`, the tag is a system tag. You can create and edit system tags and their assignments
            only on a backup server managed by Veeam Service Provider Console.
        is_multivalue (bool): If `true`, an entity can have more than one value of this tag key. If `false`, an entity
            can have only one value of this key.
        is_inheritable (bool): If `true`, child objects in the inventory hierarchy inherit the tag. If `false`, the tag
            applies only to the entity that it is assigned to.
        propagate_job_tag_to_backup (bool): If `true`, the tag assigned to a job is also assigned to the backups that
            the job creates. If `false`, the tag stays on the job only.
    """

    id: UUID
    key: str
    is_system: bool
    is_multivalue: bool
    is_inheritable: bool
    propagate_job_tag_to_backup: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        key = self.key

        is_system = self.is_system

        is_multivalue = self.is_multivalue

        is_inheritable = self.is_inheritable

        propagate_job_tag_to_backup = self.propagate_job_tag_to_backup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "key": key,
                "isSystem": is_system,
                "isMultivalue": is_multivalue,
                "isInheritable": is_inheritable,
                "propagateJobTagToBackup": propagate_job_tag_to_backup,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        key = d.pop("key")

        is_system = d.pop("isSystem")

        is_multivalue = d.pop("isMultivalue")

        is_inheritable = d.pop("isInheritable")

        propagate_job_tag_to_backup = d.pop("propagateJobTagToBackup")

        resource_tag_definition_model = cls(
            id=id,
            key=key,
            is_system=is_system,
            is_multivalue=is_multivalue,
            is_inheritable=is_inheritable,
            propagate_job_tag_to_backup=propagate_job_tag_to_backup,
        )

        resource_tag_definition_model.additional_properties = d
        return resource_tag_definition_model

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
