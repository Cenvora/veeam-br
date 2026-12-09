from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_object_model import AgentObjectModel


T = TypeVar("T", bound="AgentQuickBackupSpec")


@_attrs_define
class AgentQuickBackupSpec:
    """Settings for starting quick backup for multiple agent-managed machines.

    Attributes:
        objects (list[AgentObjectModel]): Array of agent-managed machines for which you want to perform quick backup.
            Machines that belong to the same parent agent backup job are processed together by a single run of that job.
    """

    objects: list[AgentObjectModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        objects = []
        for objects_item_data in self.objects:
            objects_item = objects_item_data.to_dict()
            objects.append(objects_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objects": objects,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agent_object_model import AgentObjectModel

        d = dict(src_dict)
        objects = []
        _objects = d.pop("objects")
        for objects_item_data in _objects:
            objects_item = AgentObjectModel.from_dict(objects_item_data)

            objects.append(objects_item)

        agent_quick_backup_spec = cls(
            objects=objects,
        )

        agent_quick_backup_spec.additional_properties = d
        return agent_quick_backup_spec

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
