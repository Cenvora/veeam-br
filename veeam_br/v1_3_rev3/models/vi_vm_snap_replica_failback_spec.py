from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.replica_failback_general_settings_spec import (
        ReplicaFailbackGeneralSettingsSpec,
    )
    from ..models.vi_vm_snapshot_replica_failback_item_spec import (
        ViVMSnapshotReplicaFailbackItemSpec,
    )


T = TypeVar("T", bound="ViVMSnapReplicaFailbackSpec")


@_attrs_define
class ViVMSnapReplicaFailbackSpec:
    """Settings for failback of VMware vSphere snapshot replicas.

    Attributes:
        restore_point_failback_items (list[ViVMSnapshotReplicaFailbackItemSpec]): Array of replica restore points from
            which you want to fail back, with failback settings for each restore point.
        general_settings (ReplicaFailbackGeneralSettingsSpec | Unset): Settings for replica failback.
    """

    restore_point_failback_items: list[ViVMSnapshotReplicaFailbackItemSpec]
    general_settings: ReplicaFailbackGeneralSettingsSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_point_failback_items = []
        for restore_point_failback_items_item_data in self.restore_point_failback_items:
            restore_point_failback_items_item = (
                restore_point_failback_items_item_data.to_dict()
            )
            restore_point_failback_items.append(restore_point_failback_items_item)

        general_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.general_settings, Unset):
            general_settings = self.general_settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restorePointFailbackItems": restore_point_failback_items,
            }
        )
        if general_settings is not UNSET:
            field_dict["generalSettings"] = general_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.replica_failback_general_settings_spec import (
            ReplicaFailbackGeneralSettingsSpec,
        )
        from ..models.vi_vm_snapshot_replica_failback_item_spec import (
            ViVMSnapshotReplicaFailbackItemSpec,
        )

        d = dict(src_dict)
        restore_point_failback_items = []
        _restore_point_failback_items = d.pop("restorePointFailbackItems")
        for restore_point_failback_items_item_data in _restore_point_failback_items:
            restore_point_failback_items_item = (
                ViVMSnapshotReplicaFailbackItemSpec.from_dict(
                    restore_point_failback_items_item_data
                )
            )

            restore_point_failback_items.append(restore_point_failback_items_item)

        _general_settings = d.pop("generalSettings", UNSET)
        general_settings: ReplicaFailbackGeneralSettingsSpec | Unset
        if isinstance(_general_settings, Unset):
            general_settings = UNSET
        else:
            general_settings = ReplicaFailbackGeneralSettingsSpec.from_dict(
                _general_settings
            )

        vi_vm_snap_replica_failback_spec = cls(
            restore_point_failback_items=restore_point_failback_items,
            general_settings=general_settings,
        )

        vi_vm_snap_replica_failback_spec.additional_properties = d
        return vi_vm_snap_replica_failback_spec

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
