from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTagDefinitionSpec")


@_attrs_define
class ResourceTagDefinitionSpec:
    """Tag definition settings. If you create a definition, properties that the request does not contain take their default
    values. If you edit a definition, properties that the request does not contain keep their current values.

        Attributes:
            key (str): Tag key. If you edit a definition, a new key renames the definition. The key must not be used by
                another definition.
            is_system (bool | Unset): If `true`, the tag is a system tag. You can create and edit system tags and their
                assignments only on a backup server managed by Veeam Service Provider Console. Default: False.
            is_multivalue (bool | Unset): If `true`, an entity can have more than one value of this tag key. If `false`, an
                entity can have only one value of this key. Default: True.
            is_inheritable (bool | Unset): If `true`, child objects in the inventory hierarchy inherit the tag. If `false`,
                the tag applies only to the entity that it is assigned to. Default: True.
            propagate_job_tag_to_backup (bool | Unset): If `true`, the tag assigned to a job is also assigned to the backups
                that the job creates. If `false`, the tag stays on the job only. Default: False.
    """

    key: str
    is_system: bool | Unset = False
    is_multivalue: bool | Unset = True
    is_inheritable: bool | Unset = True
    propagate_job_tag_to_backup: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        is_system = self.is_system

        is_multivalue = self.is_multivalue

        is_inheritable = self.is_inheritable

        propagate_job_tag_to_backup = self.propagate_job_tag_to_backup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
            }
        )
        if is_system is not UNSET:
            field_dict["isSystem"] = is_system
        if is_multivalue is not UNSET:
            field_dict["isMultivalue"] = is_multivalue
        if is_inheritable is not UNSET:
            field_dict["isInheritable"] = is_inheritable
        if propagate_job_tag_to_backup is not UNSET:
            field_dict["propagateJobTagToBackup"] = propagate_job_tag_to_backup

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        is_system = d.pop("isSystem", UNSET)

        is_multivalue = d.pop("isMultivalue", UNSET)

        is_inheritable = d.pop("isInheritable", UNSET)

        propagate_job_tag_to_backup = d.pop("propagateJobTagToBackup", UNSET)

        resource_tag_definition_spec = cls(
            key=key,
            is_system=is_system,
            is_multivalue=is_multivalue,
            is_inheritable=is_inheritable,
            propagate_job_tag_to_backup=propagate_job_tag_to_backup,
        )

        resource_tag_definition_spec.additional_properties = d
        return resource_tag_definition_spec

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
