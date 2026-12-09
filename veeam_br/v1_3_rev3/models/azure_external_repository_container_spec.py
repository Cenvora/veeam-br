from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureExternalRepositoryContainerSpec")


@_attrs_define
class AzureExternalRepositoryContainerSpec:
    """Container settings of the Microsoft Azure Blob external repository.

    Attributes:
        region_id (str): ID of the Microsoft Azure region where the container is located.
        container_name (str): Name of the Microsoft Azure Blob container that stores the cloud-native backups.
        folder_name (str): Name of the folder in the container where the cloud-native backups are stored.
        immutability_enabled (bool | Unset): If `true`, immutability is enabled for the container. Veeam Backup &
            Replication detects this setting and ignores the value in requests.
        import_if_folder_has_backup (bool | Unset): If `true`, the backup appliance imports the backups it finds in the
            folder instead of failing when the folder is not empty. The property applies only when you add a repository. If
            you edit a repository, Veeam Backup & Replication ignores this value.
    """

    region_id: str
    container_name: str
    folder_name: str
    immutability_enabled: bool | Unset = UNSET
    import_if_folder_has_backup: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        region_id = self.region_id

        container_name = self.container_name

        folder_name = self.folder_name

        immutability_enabled = self.immutability_enabled

        import_if_folder_has_backup = self.import_if_folder_has_backup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "regionId": region_id,
                "containerName": container_name,
                "folderName": folder_name,
            }
        )
        if immutability_enabled is not UNSET:
            field_dict["immutabilityEnabled"] = immutability_enabled
        if import_if_folder_has_backup is not UNSET:
            field_dict["importIfFolderHasBackup"] = import_if_folder_has_backup

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region_id = d.pop("regionId")

        container_name = d.pop("containerName")

        folder_name = d.pop("folderName")

        immutability_enabled = d.pop("immutabilityEnabled", UNSET)

        import_if_folder_has_backup = d.pop("importIfFolderHasBackup", UNSET)

        azure_external_repository_container_spec = cls(
            region_id=region_id,
            container_name=container_name,
            folder_name=folder_name,
            immutability_enabled=immutability_enabled,
            import_if_folder_has_backup=import_if_folder_has_backup,
        )

        azure_external_repository_container_spec.additional_properties = d
        return azure_external_repository_container_spec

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
