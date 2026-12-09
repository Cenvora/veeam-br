from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_notification_settings_model import (
        ApplicationBackupPolicyNotificationSettingsModel,
    )
    from ..models.ms_sql_backup_policy_backup_settings_model import (
        MsSqlBackupPolicyBackupSettingsModel,
    )
    from ..models.ms_sql_backup_policy_storage_settings_model import (
        MsSqlBackupPolicyStorageSettingsModel,
    )
    from ..models.ms_sql_options_model import MsSqlOptionsModel


T = TypeVar("T", bound="MsSqlBackupPolicyAdvancedSettingsModel")


@_attrs_define
class MsSqlBackupPolicyAdvancedSettingsModel:
    """Microsoft SQL Server application backup policy advanced settings.

    Attributes:
        backup (MsSqlBackupPolicyBackupSettingsModel | Unset): Backup settings of the Microsoft SQL Server application
            backup policy. You cannot set both `copyOnlyBackupEnabled` and `differentialBackupsEnabled` to `true` because a
            copy-only full backup does not reset the differential base.
        storage_data (MsSqlBackupPolicyStorageSettingsModel | Unset): Advanced storage settings of a Microsoft SQL
            Server application backup policy.
        notifications (ApplicationBackupPolicyNotificationSettingsModel | Unset): Notification settings.
        ms_sql (MsSqlOptionsModel | Unset): Microsoft SQL Server settings for the policy.
    """

    backup: MsSqlBackupPolicyBackupSettingsModel | Unset = UNSET
    storage_data: MsSqlBackupPolicyStorageSettingsModel | Unset = UNSET
    notifications: ApplicationBackupPolicyNotificationSettingsModel | Unset = UNSET
    ms_sql: MsSqlOptionsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backup: dict[str, Any] | Unset = UNSET
        if not isinstance(self.backup, Unset):
            backup = self.backup.to_dict()

        storage_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.storage_data, Unset):
            storage_data = self.storage_data.to_dict()

        notifications: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notifications, Unset):
            notifications = self.notifications.to_dict()

        ms_sql: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ms_sql, Unset):
            ms_sql = self.ms_sql.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup is not UNSET:
            field_dict["backup"] = backup
        if storage_data is not UNSET:
            field_dict["storageData"] = storage_data
        if notifications is not UNSET:
            field_dict["notifications"] = notifications
        if ms_sql is not UNSET:
            field_dict["msSql"] = ms_sql

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_notification_settings_model import (
            ApplicationBackupPolicyNotificationSettingsModel,
        )
        from ..models.ms_sql_backup_policy_backup_settings_model import (
            MsSqlBackupPolicyBackupSettingsModel,
        )
        from ..models.ms_sql_backup_policy_storage_settings_model import (
            MsSqlBackupPolicyStorageSettingsModel,
        )
        from ..models.ms_sql_options_model import MsSqlOptionsModel

        d = dict(src_dict)
        _backup = d.pop("backup", UNSET)
        backup: MsSqlBackupPolicyBackupSettingsModel | Unset
        if isinstance(_backup, Unset):
            backup = UNSET
        else:
            backup = MsSqlBackupPolicyBackupSettingsModel.from_dict(_backup)

        _storage_data = d.pop("storageData", UNSET)
        storage_data: MsSqlBackupPolicyStorageSettingsModel | Unset
        if isinstance(_storage_data, Unset):
            storage_data = UNSET
        else:
            storage_data = MsSqlBackupPolicyStorageSettingsModel.from_dict(
                _storage_data
            )

        _notifications = d.pop("notifications", UNSET)
        notifications: ApplicationBackupPolicyNotificationSettingsModel | Unset
        if isinstance(_notifications, Unset):
            notifications = UNSET
        else:
            notifications = ApplicationBackupPolicyNotificationSettingsModel.from_dict(
                _notifications
            )

        _ms_sql = d.pop("msSql", UNSET)
        ms_sql: MsSqlOptionsModel | Unset
        if isinstance(_ms_sql, Unset):
            ms_sql = UNSET
        else:
            ms_sql = MsSqlOptionsModel.from_dict(_ms_sql)

        ms_sql_backup_policy_advanced_settings_model = cls(
            backup=backup,
            storage_data=storage_data,
            notifications=notifications,
            ms_sql=ms_sql,
        )

        ms_sql_backup_policy_advanced_settings_model.additional_properties = d
        return ms_sql_backup_policy_advanced_settings_model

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
