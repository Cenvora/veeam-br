from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_capacity_tier_copy_scope import ECapacityTierCopyScope
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_health_check_settings_models import (
        BackupHealthCheckSettingsModels,
    )
    from ..models.backup_storage_settings_encryption_model import (
        BackupStorageSettingsEncryptionModel,
    )
    from ..models.backup_window_setting_model import BackupWindowSettingModel
    from ..models.capacity_extent_model import CapacityExtentModel
    from ..models.capacity_tier_override_policy_model import (
        CapacityTierOverridePolicyModel,
    )


T = TypeVar("T", bound="CapacityTierModel")


@_attrs_define
class CapacityTierModel:
    """Capacity tier.

    Attributes:
        is_enabled (bool): If `true`, the capacity tier is enabled.
        extents (list[CapacityExtentModel] | Unset): Array of capacity extents.
        offload_window (BackupWindowSettingModel | Unset): Time scheme that defines permitted days and hours for the job
            to start.
        backup_health (BackupHealthCheckSettingsModels | Unset): Health check settings for the latest restore point in
            the backup chain.
        copy_policy_enabled (bool | Unset): If `true`, Veeam Backup & Replication copies backups from the performance
            extents to the capacity extent as soon as the backups are created.
        move_policy_enabled (bool | Unset): If `true`, Veeam Backup & Replication moves backup files that belong to
            inactive backup chains from the performance extents to the capacity extent.
        operational_restore_period_days (int | Unset): Number of days after which inactive backup chains on the
            performance extents are moved to the capacity extent. Specify *0* to offload inactive backup chains on the same
            day they are created.
        override_policy (CapacityTierOverridePolicyModel | Unset): Policy that overrides the move policy if the scale-
            out backup repository reaches a certain space threshold.
        encryption (BackupStorageSettingsEncryptionModel | Unset): Encryption of backup files.
        copy_existing_backups_scope (ECapacityTierCopyScope | Unset): Scope of existing backups that are copied to the
            capacity tier when the copy policy is enabled for the first time. Veeam Backup & Replication applies the setting
            only when you save the repository, and the response does not contain the setting. The default value is `Latest`.

            | Enum Value | Description |
            |---|---|
            | All | All existing backups are copied. |
            | Latest | Only the latest backup chains are copied. For plug-in backups, only new backups are copied. |
        copy_existing_plugin_backups_scope (ECapacityTierCopyScope | Unset): Scope of existing backups that are copied
            to the capacity tier when the copy policy is enabled for the first time. Veeam Backup & Replication applies the
            setting only when you save the repository, and the response does not contain the setting. The default value is
            `Latest`.

            | Enum Value | Description |
            |---|---|
            | All | All existing backups are copied. |
            | Latest | Only the latest backup chains are copied. For plug-in backups, only new backups are copied. |
    """

    is_enabled: bool
    extents: list[CapacityExtentModel] | Unset = UNSET
    offload_window: BackupWindowSettingModel | Unset = UNSET
    backup_health: BackupHealthCheckSettingsModels | Unset = UNSET
    copy_policy_enabled: bool | Unset = UNSET
    move_policy_enabled: bool | Unset = UNSET
    operational_restore_period_days: int | Unset = UNSET
    override_policy: CapacityTierOverridePolicyModel | Unset = UNSET
    encryption: BackupStorageSettingsEncryptionModel | Unset = UNSET
    copy_existing_backups_scope: ECapacityTierCopyScope | Unset = UNSET
    copy_existing_plugin_backups_scope: ECapacityTierCopyScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        extents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.extents, Unset):
            extents = []
            for extents_item_data in self.extents:
                extents_item = extents_item_data.to_dict()
                extents.append(extents_item)

        offload_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.offload_window, Unset):
            offload_window = self.offload_window.to_dict()

        backup_health: dict[str, Any] | Unset = UNSET
        if not isinstance(self.backup_health, Unset):
            backup_health = self.backup_health.to_dict()

        copy_policy_enabled = self.copy_policy_enabled

        move_policy_enabled = self.move_policy_enabled

        operational_restore_period_days = self.operational_restore_period_days

        override_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.override_policy, Unset):
            override_policy = self.override_policy.to_dict()

        encryption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.to_dict()

        copy_existing_backups_scope: str | Unset = UNSET
        if not isinstance(self.copy_existing_backups_scope, Unset):
            copy_existing_backups_scope = self.copy_existing_backups_scope.value

        copy_existing_plugin_backups_scope: str | Unset = UNSET
        if not isinstance(self.copy_existing_plugin_backups_scope, Unset):
            copy_existing_plugin_backups_scope = (
                self.copy_existing_plugin_backups_scope.value
            )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
            }
        )
        if extents is not UNSET:
            field_dict["extents"] = extents
        if offload_window is not UNSET:
            field_dict["offloadWindow"] = offload_window
        if backup_health is not UNSET:
            field_dict["backupHealth"] = backup_health
        if copy_policy_enabled is not UNSET:
            field_dict["copyPolicyEnabled"] = copy_policy_enabled
        if move_policy_enabled is not UNSET:
            field_dict["movePolicyEnabled"] = move_policy_enabled
        if operational_restore_period_days is not UNSET:
            field_dict["operationalRestorePeriodDays"] = operational_restore_period_days
        if override_policy is not UNSET:
            field_dict["overridePolicy"] = override_policy
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if copy_existing_backups_scope is not UNSET:
            field_dict["copyExistingBackupsScope"] = copy_existing_backups_scope
        if copy_existing_plugin_backups_scope is not UNSET:
            field_dict["copyExistingPluginBackupsScope"] = (
                copy_existing_plugin_backups_scope
            )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_health_check_settings_models import (
            BackupHealthCheckSettingsModels,
        )
        from ..models.backup_storage_settings_encryption_model import (
            BackupStorageSettingsEncryptionModel,
        )
        from ..models.backup_window_setting_model import BackupWindowSettingModel
        from ..models.capacity_extent_model import CapacityExtentModel
        from ..models.capacity_tier_override_policy_model import (
            CapacityTierOverridePolicyModel,
        )

        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        _extents = d.pop("extents", UNSET)
        extents: list[CapacityExtentModel] | Unset = UNSET
        if _extents is not UNSET:
            extents = []
            for extents_item_data in _extents:
                extents_item = CapacityExtentModel.from_dict(extents_item_data)

                extents.append(extents_item)

        _offload_window = d.pop("offloadWindow", UNSET)
        offload_window: BackupWindowSettingModel | Unset
        if isinstance(_offload_window, Unset):
            offload_window = UNSET
        else:
            offload_window = BackupWindowSettingModel.from_dict(_offload_window)

        _backup_health = d.pop("backupHealth", UNSET)
        backup_health: BackupHealthCheckSettingsModels | Unset
        if isinstance(_backup_health, Unset):
            backup_health = UNSET
        else:
            backup_health = BackupHealthCheckSettingsModels.from_dict(_backup_health)

        copy_policy_enabled = d.pop("copyPolicyEnabled", UNSET)

        move_policy_enabled = d.pop("movePolicyEnabled", UNSET)

        operational_restore_period_days = d.pop("operationalRestorePeriodDays", UNSET)

        _override_policy = d.pop("overridePolicy", UNSET)
        override_policy: CapacityTierOverridePolicyModel | Unset
        if isinstance(_override_policy, Unset):
            override_policy = UNSET
        else:
            override_policy = CapacityTierOverridePolicyModel.from_dict(
                _override_policy
            )

        _encryption = d.pop("encryption", UNSET)
        encryption: BackupStorageSettingsEncryptionModel | Unset
        if isinstance(_encryption, Unset):
            encryption = UNSET
        else:
            encryption = BackupStorageSettingsEncryptionModel.from_dict(_encryption)

        _copy_existing_backups_scope = d.pop("copyExistingBackupsScope", UNSET)
        copy_existing_backups_scope: ECapacityTierCopyScope | Unset
        if isinstance(_copy_existing_backups_scope, Unset):
            copy_existing_backups_scope = UNSET
        else:
            copy_existing_backups_scope = ECapacityTierCopyScope(
                _copy_existing_backups_scope
            )

        _copy_existing_plugin_backups_scope = d.pop(
            "copyExistingPluginBackupsScope", UNSET
        )
        copy_existing_plugin_backups_scope: ECapacityTierCopyScope | Unset
        if isinstance(_copy_existing_plugin_backups_scope, Unset):
            copy_existing_plugin_backups_scope = UNSET
        else:
            copy_existing_plugin_backups_scope = ECapacityTierCopyScope(
                _copy_existing_plugin_backups_scope
            )

        capacity_tier_model = cls(
            is_enabled=is_enabled,
            extents=extents,
            offload_window=offload_window,
            backup_health=backup_health,
            copy_policy_enabled=copy_policy_enabled,
            move_policy_enabled=move_policy_enabled,
            operational_restore_period_days=operational_restore_period_days,
            override_policy=override_policy,
            encryption=encryption,
            copy_existing_backups_scope=copy_existing_backups_scope,
            copy_existing_plugin_backups_scope=copy_existing_plugin_backups_scope,
        )

        capacity_tier_model.additional_properties = d
        return capacity_tier_model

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
