from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.file_backup_storage_settings_model import (
        FileBackupStorageSettingsModel,
    )
    from ..models.unstructured_data_cold_storage_retrieval_settings import (
        UnstructuredDataColdStorageRetrievalSettings,
    )


T = TypeVar("T", bound="CopyBackupSpec")


@_attrs_define
class CopyBackupSpec:
    """Backup copy settings.

    Attributes:
        backup_ids (list[UUID]): Array of IDs of the unstructured data backups that you want to copy. To get the IDs,
            run the [Get All Backups](Backups#operation/GetAllBackups) request.
        backup_repository (UUID): Backup repository ID. To get the ID, run the [Get All
            Repositories](Repositories#operation/GetAllRepositories) request.
        archive_repository (UUID | Unset): Archive repository ID. To get the ID, run the [Get All
            Repositories](Repositories#operation/GetAllRepositories) request.
        cold_storage_retrieval_settings (UnstructuredDataColdStorageRetrievalSettings | Unset): Settings for retrieving
            data from cold storage.
        storage_data (FileBackupStorageSettingsModel | Unset): Storage settings for file share backup.
    """

    backup_ids: list[UUID]
    backup_repository: UUID
    archive_repository: UUID | Unset = UNSET
    cold_storage_retrieval_settings: (
        UnstructuredDataColdStorageRetrievalSettings | Unset
    ) = UNSET
    storage_data: FileBackupStorageSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backup_ids = []
        for backup_ids_item_data in self.backup_ids:
            backup_ids_item = str(backup_ids_item_data)
            backup_ids.append(backup_ids_item)

        backup_repository = str(self.backup_repository)

        archive_repository: str | Unset = UNSET
        if not isinstance(self.archive_repository, Unset):
            archive_repository = str(self.archive_repository)

        cold_storage_retrieval_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cold_storage_retrieval_settings, Unset):
            cold_storage_retrieval_settings = (
                self.cold_storage_retrieval_settings.to_dict()
            )

        storage_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.storage_data, Unset):
            storage_data = self.storage_data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backupIds": backup_ids,
                "backupRepository": backup_repository,
            }
        )
        if archive_repository is not UNSET:
            field_dict["archiveRepository"] = archive_repository
        if cold_storage_retrieval_settings is not UNSET:
            field_dict["coldStorageRetrievalSettings"] = cold_storage_retrieval_settings
        if storage_data is not UNSET:
            field_dict["storageData"] = storage_data

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.file_backup_storage_settings_model import (
            FileBackupStorageSettingsModel,
        )
        from ..models.unstructured_data_cold_storage_retrieval_settings import (
            UnstructuredDataColdStorageRetrievalSettings,
        )

        d = dict(src_dict)
        backup_ids = []
        _backup_ids = d.pop("backupIds")
        for backup_ids_item_data in _backup_ids:
            backup_ids_item = UUID(backup_ids_item_data)

            backup_ids.append(backup_ids_item)

        backup_repository = UUID(d.pop("backupRepository"))

        _archive_repository = d.pop("archiveRepository", UNSET)
        archive_repository: UUID | Unset
        if isinstance(_archive_repository, Unset):
            archive_repository = UNSET
        else:
            archive_repository = UUID(_archive_repository)

        _cold_storage_retrieval_settings = d.pop("coldStorageRetrievalSettings", UNSET)
        cold_storage_retrieval_settings: (
            UnstructuredDataColdStorageRetrievalSettings | Unset
        )
        if isinstance(_cold_storage_retrieval_settings, Unset):
            cold_storage_retrieval_settings = UNSET
        else:
            cold_storage_retrieval_settings = (
                UnstructuredDataColdStorageRetrievalSettings.from_dict(
                    _cold_storage_retrieval_settings
                )
            )

        _storage_data = d.pop("storageData", UNSET)
        storage_data: FileBackupStorageSettingsModel | Unset
        if isinstance(_storage_data, Unset):
            storage_data = UNSET
        else:
            storage_data = FileBackupStorageSettingsModel.from_dict(_storage_data)

        copy_backup_spec = cls(
            backup_ids=backup_ids,
            backup_repository=backup_repository,
            archive_repository=archive_repository,
            cold_storage_retrieval_settings=cold_storage_retrieval_settings,
            storage_data=storage_data,
        )

        copy_backup_spec.additional_properties = d
        return copy_backup_spec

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
