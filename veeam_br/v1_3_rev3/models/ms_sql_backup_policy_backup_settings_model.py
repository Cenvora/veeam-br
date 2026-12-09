from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_full_settings_model import ActiveFullSettingsModel


T = TypeVar("T", bound="MsSqlBackupPolicyBackupSettingsModel")


@_attrs_define
class MsSqlBackupPolicyBackupSettingsModel:
    """Backup settings of the Microsoft SQL Server application backup policy. You cannot set both `copyOnlyBackupEnabled`
    and `differentialBackupsEnabled` to `true` because a copy-only full backup does not reset the differential base.

        Attributes:
            full_backup_schedule (ActiveFullSettingsModel | Unset): Active full backup settings.
            copy_only_backup_enabled (bool | Unset): If `true`, full backups are created in copy-only mode and do not reset
                the Microsoft SQL Server differential base. If you omit the property and `differentialBackupsEnabled` is `true`,
                Veeam Backup & Replication sets the property to `false`.
            differential_backups_enabled (bool | Unset): If `true`, differential backups run on the configured schedule. If
                `false`, a scheduled differential backup runs as a full backup. If you omit the property and
                `copyOnlyBackupEnabled` is `true`, Veeam Backup & Replication sets the property to `false`.
    """

    full_backup_schedule: ActiveFullSettingsModel | Unset = UNSET
    copy_only_backup_enabled: bool | Unset = UNSET
    differential_backups_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        full_backup_schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.full_backup_schedule, Unset):
            full_backup_schedule = self.full_backup_schedule.to_dict()

        copy_only_backup_enabled = self.copy_only_backup_enabled

        differential_backups_enabled = self.differential_backups_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if full_backup_schedule is not UNSET:
            field_dict["fullBackupSchedule"] = full_backup_schedule
        if copy_only_backup_enabled is not UNSET:
            field_dict["copyOnlyBackupEnabled"] = copy_only_backup_enabled
        if differential_backups_enabled is not UNSET:
            field_dict["differentialBackupsEnabled"] = differential_backups_enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_full_settings_model import ActiveFullSettingsModel

        d = dict(src_dict)
        _full_backup_schedule = d.pop("fullBackupSchedule", UNSET)
        full_backup_schedule: ActiveFullSettingsModel | Unset
        if isinstance(_full_backup_schedule, Unset):
            full_backup_schedule = UNSET
        else:
            full_backup_schedule = ActiveFullSettingsModel.from_dict(
                _full_backup_schedule
            )

        copy_only_backup_enabled = d.pop("copyOnlyBackupEnabled", UNSET)

        differential_backups_enabled = d.pop("differentialBackupsEnabled", UNSET)

        ms_sql_backup_policy_backup_settings_model = cls(
            full_backup_schedule=full_backup_schedule,
            copy_only_backup_enabled=copy_only_backup_enabled,
            differential_backups_enabled=differential_backups_enabled,
        )

        ms_sql_backup_policy_backup_settings_model.additional_properties = d
        return ms_sql_backup_policy_backup_settings_model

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
