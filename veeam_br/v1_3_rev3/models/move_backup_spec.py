from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_compression_level import ECompressionLevel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_storage_settings_encryption_model import (
        BackupStorageSettingsEncryptionModel,
    )


T = TypeVar("T", bound="MoveBackupSpec")


@_attrs_define
class MoveBackupSpec:
    """Settings for moving a backup to another repository.

    Attributes:
        target_repository_id (UUID): ID of the target backup repository. To get the ID, run the [Get All
            Repositories](Repositories#operation/GetAllRepositories) or [Get All Scale-Out Backup
            Repositories](Repositories#operation/GetAllScaleOutRepositories) request.
        compression_level (ECompressionLevel | Unset): Compression level.
        encryption (BackupStorageSettingsEncryptionModel | Unset): Encryption of backup files.
    """

    target_repository_id: UUID
    compression_level: ECompressionLevel | Unset = UNSET
    encryption: BackupStorageSettingsEncryptionModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_repository_id = str(self.target_repository_id)

        compression_level: str | Unset = UNSET
        if not isinstance(self.compression_level, Unset):
            compression_level = self.compression_level.value

        encryption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "targetRepositoryId": target_repository_id,
            }
        )
        if compression_level is not UNSET:
            field_dict["compressionLevel"] = compression_level
        if encryption is not UNSET:
            field_dict["encryption"] = encryption

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_storage_settings_encryption_model import (
            BackupStorageSettingsEncryptionModel,
        )

        d = dict(src_dict)
        target_repository_id = UUID(d.pop("targetRepositoryId"))

        _compression_level = d.pop("compressionLevel", UNSET)
        compression_level: ECompressionLevel | Unset
        if isinstance(_compression_level, Unset):
            compression_level = UNSET
        else:
            compression_level = ECompressionLevel(_compression_level)

        _encryption = d.pop("encryption", UNSET)
        encryption: BackupStorageSettingsEncryptionModel | Unset
        if isinstance(_encryption, Unset):
            encryption = UNSET
        else:
            encryption = BackupStorageSettingsEncryptionModel.from_dict(_encryption)

        move_backup_spec = cls(
            target_repository_id=target_repository_id,
            compression_level=compression_level,
            encryption=encryption,
        )

        move_backup_spec.additional_properties = d
        return move_backup_spec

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
