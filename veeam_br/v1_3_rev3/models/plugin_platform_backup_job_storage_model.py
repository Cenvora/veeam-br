from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_full_settings_model import ActiveFullSettingsModel
    from ..models.backup_health_check_settings_models import (
        BackupHealthCheckSettingsModels,
    )
    from ..models.backup_job_retention_policy_settings_model import (
        BackupJobRetentionPolicySettingsModel,
    )
    from ..models.gfs_policy_settings_model import GFSPolicySettingsModel
    from ..models.synthetic_full_settings_model import SyntheticFullSettingsModel


T = TypeVar("T", bound="PluginPlatformBackupJobStorageModel")


@_attrs_define
class PluginPlatformBackupJobStorageModel:
    """Storage settings for a Red Hat OpenStack or Virtuozzo backup job.

    Attributes:
        backup_repository_id (UUID): ID of the backup repository. To get the ID, run the [Get All
            Repositories](Repositories#operation/GetAllRepositories) or [Get All Scale-Out Backup
            Repositories](Repositories#operation/GetAllScaleOutRepositories) request.
        retention_policy (BackupJobRetentionPolicySettingsModel): Retention policy settings.
        gfs_policy (GFSPolicySettingsModel | Unset): GFS retention policy settings.
        active_full (ActiveFullSettingsModel | Unset): Active full backup settings.
        synthetic_full (SyntheticFullSettingsModel | Unset): Synthetic full backup settings.
        health_check (BackupHealthCheckSettingsModels | Unset): Health check settings for the latest restore point in
            the backup chain.
    """

    backup_repository_id: UUID
    retention_policy: BackupJobRetentionPolicySettingsModel
    gfs_policy: GFSPolicySettingsModel | Unset = UNSET
    active_full: ActiveFullSettingsModel | Unset = UNSET
    synthetic_full: SyntheticFullSettingsModel | Unset = UNSET
    health_check: BackupHealthCheckSettingsModels | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backup_repository_id = str(self.backup_repository_id)

        retention_policy = self.retention_policy.to_dict()

        gfs_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gfs_policy, Unset):
            gfs_policy = self.gfs_policy.to_dict()

        active_full: dict[str, Any] | Unset = UNSET
        if not isinstance(self.active_full, Unset):
            active_full = self.active_full.to_dict()

        synthetic_full: dict[str, Any] | Unset = UNSET
        if not isinstance(self.synthetic_full, Unset):
            synthetic_full = self.synthetic_full.to_dict()

        health_check: dict[str, Any] | Unset = UNSET
        if not isinstance(self.health_check, Unset):
            health_check = self.health_check.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backupRepositoryId": backup_repository_id,
                "retentionPolicy": retention_policy,
            }
        )
        if gfs_policy is not UNSET:
            field_dict["gfsPolicy"] = gfs_policy
        if active_full is not UNSET:
            field_dict["activeFull"] = active_full
        if synthetic_full is not UNSET:
            field_dict["syntheticFull"] = synthetic_full
        if health_check is not UNSET:
            field_dict["healthCheck"] = health_check

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_full_settings_model import ActiveFullSettingsModel
        from ..models.backup_health_check_settings_models import (
            BackupHealthCheckSettingsModels,
        )
        from ..models.backup_job_retention_policy_settings_model import (
            BackupJobRetentionPolicySettingsModel,
        )
        from ..models.gfs_policy_settings_model import GFSPolicySettingsModel
        from ..models.synthetic_full_settings_model import SyntheticFullSettingsModel

        d = dict(src_dict)
        backup_repository_id = UUID(d.pop("backupRepositoryId"))

        retention_policy = BackupJobRetentionPolicySettingsModel.from_dict(
            d.pop("retentionPolicy")
        )

        _gfs_policy = d.pop("gfsPolicy", UNSET)
        gfs_policy: GFSPolicySettingsModel | Unset
        if isinstance(_gfs_policy, Unset):
            gfs_policy = UNSET
        else:
            gfs_policy = GFSPolicySettingsModel.from_dict(_gfs_policy)

        _active_full = d.pop("activeFull", UNSET)
        active_full: ActiveFullSettingsModel | Unset
        if isinstance(_active_full, Unset):
            active_full = UNSET
        else:
            active_full = ActiveFullSettingsModel.from_dict(_active_full)

        _synthetic_full = d.pop("syntheticFull", UNSET)
        synthetic_full: SyntheticFullSettingsModel | Unset
        if isinstance(_synthetic_full, Unset):
            synthetic_full = UNSET
        else:
            synthetic_full = SyntheticFullSettingsModel.from_dict(_synthetic_full)

        _health_check = d.pop("healthCheck", UNSET)
        health_check: BackupHealthCheckSettingsModels | Unset
        if isinstance(_health_check, Unset):
            health_check = UNSET
        else:
            health_check = BackupHealthCheckSettingsModels.from_dict(_health_check)

        plugin_platform_backup_job_storage_model = cls(
            backup_repository_id=backup_repository_id,
            retention_policy=retention_policy,
            gfs_policy=gfs_policy,
            active_full=active_full,
            synthetic_full=synthetic_full,
            health_check=health_check,
        )

        plugin_platform_backup_job_storage_model.additional_properties = d
        return plugin_platform_backup_job_storage_model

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
