from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_oracle_rman_compression_level import EOracleRmanCompressionLevel
from ..models.e_oracle_rman_compression_mode import EOracleRmanCompressionMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_storage_settings_encryption_model import (
        BackupStorageSettingsEncryptionModel,
    )


T = TypeVar("T", bound="OracleRmanBackupPolicyStorageSettingsModel")


@_attrs_define
class OracleRmanBackupPolicyStorageSettingsModel:
    """Advanced storage settings of an Oracle RMAN application backup policy.

    Attributes:
        encryption (BackupStorageSettingsEncryptionModel | Unset): Encryption of backup files.
        compression_enabled (bool | Unset): If `true`, backup data is compressed with the engine selected by
            `compressionMode`.
        compression_mode (EOracleRmanCompressionMode | Unset): Compression engine for Oracle RMAN backups.
        rman_compression_level (EOracleRmanCompressionLevel | Unset): Level of compression performed by Oracle RMAN. The
            value applies only if `compressionMode` is `Rman`.
    """

    encryption: BackupStorageSettingsEncryptionModel | Unset = UNSET
    compression_enabled: bool | Unset = UNSET
    compression_mode: EOracleRmanCompressionMode | Unset = UNSET
    rman_compression_level: EOracleRmanCompressionLevel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        encryption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.to_dict()

        compression_enabled = self.compression_enabled

        compression_mode: str | Unset = UNSET
        if not isinstance(self.compression_mode, Unset):
            compression_mode = self.compression_mode.value

        rman_compression_level: str | Unset = UNSET
        if not isinstance(self.rman_compression_level, Unset):
            rman_compression_level = self.rman_compression_level.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if compression_enabled is not UNSET:
            field_dict["compressionEnabled"] = compression_enabled
        if compression_mode is not UNSET:
            field_dict["compressionMode"] = compression_mode
        if rman_compression_level is not UNSET:
            field_dict["rmanCompressionLevel"] = rman_compression_level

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

        _compression_mode = d.pop("compressionMode", UNSET)
        compression_mode: EOracleRmanCompressionMode | Unset
        if isinstance(_compression_mode, Unset):
            compression_mode = UNSET
        else:
            compression_mode = EOracleRmanCompressionMode(_compression_mode)

        _rman_compression_level = d.pop("rmanCompressionLevel", UNSET)
        rman_compression_level: EOracleRmanCompressionLevel | Unset
        if isinstance(_rman_compression_level, Unset):
            rman_compression_level = UNSET
        else:
            rman_compression_level = EOracleRmanCompressionLevel(
                _rman_compression_level
            )

        oracle_rman_backup_policy_storage_settings_model = cls(
            encryption=encryption,
            compression_enabled=compression_enabled,
            compression_mode=compression_mode,
            rman_compression_level=rman_compression_level,
        )

        oracle_rman_backup_policy_storage_settings_model.additional_properties = d
        return oracle_rman_backup_policy_storage_settings_model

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
