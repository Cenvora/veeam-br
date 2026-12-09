from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_storage_settings_encryption_model import (
        BackupStorageSettingsEncryptionModel,
    )


T = TypeVar("T", bound="MsSqlBackupPolicyStorageSettingsModel")


@_attrs_define
class MsSqlBackupPolicyStorageSettingsModel:
    """Advanced storage settings of a Microsoft SQL Server application backup policy.

    Attributes:
        encryption (BackupStorageSettingsEncryptionModel | Unset): Encryption of backup files.
        compression_enabled (bool | Unset): If `true`, backup data is compressed.
        remove_deleted_items_enabled (bool | Unset): If `true`, backups of databases that no longer exist on the
            Microsoft SQL Server instance are removed once they are older than `removeDeletedItemsAfterDays`.
        remove_deleted_items_after_days (int | Unset): Number of days to keep backups of removed databases. The value
            applies only if `removeDeletedItemsEnabled` is `true`.
    """

    encryption: BackupStorageSettingsEncryptionModel | Unset = UNSET
    compression_enabled: bool | Unset = UNSET
    remove_deleted_items_enabled: bool | Unset = UNSET
    remove_deleted_items_after_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        encryption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.to_dict()

        compression_enabled = self.compression_enabled

        remove_deleted_items_enabled = self.remove_deleted_items_enabled

        remove_deleted_items_after_days = self.remove_deleted_items_after_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if compression_enabled is not UNSET:
            field_dict["compressionEnabled"] = compression_enabled
        if remove_deleted_items_enabled is not UNSET:
            field_dict["removeDeletedItemsEnabled"] = remove_deleted_items_enabled
        if remove_deleted_items_after_days is not UNSET:
            field_dict["removeDeletedItemsAfterDays"] = remove_deleted_items_after_days

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_storage_settings_encryption_model import (
            BackupStorageSettingsEncryptionModel,
        )

        d = dict(src_dict)
        _encryption = d.pop("encryption", UNSET)
        encryption: BackupStorageSettingsEncryptionModel | Unset
        if isinstance(_encryption, Unset):
            encryption = UNSET
        else:
            encryption = BackupStorageSettingsEncryptionModel.from_dict(_encryption)

        compression_enabled = d.pop("compressionEnabled", UNSET)

        remove_deleted_items_enabled = d.pop("removeDeletedItemsEnabled", UNSET)

        remove_deleted_items_after_days = d.pop("removeDeletedItemsAfterDays", UNSET)

        ms_sql_backup_policy_storage_settings_model = cls(
            encryption=encryption,
            compression_enabled=compression_enabled,
            remove_deleted_items_enabled=remove_deleted_items_enabled,
            remove_deleted_items_after_days=remove_deleted_items_after_days,
        )

        ms_sql_backup_policy_storage_settings_model.additional_properties = d
        return ms_sql_backup_policy_storage_settings_model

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
