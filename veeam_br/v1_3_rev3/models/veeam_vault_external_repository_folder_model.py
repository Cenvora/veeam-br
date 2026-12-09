from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VeeamVaultExternalRepositoryFolderModel")


@_attrs_define
class VeeamVaultExternalRepositoryFolderModel:
    """Folder settings of the Veeam Data Cloud Vault external repository.

    Attributes:
        folder_name (str): Name of the folder in the vault storage where the cloud-native backups are stored.
        container_name (str | Unset): Name of the Amazon S3 bucket or Microsoft Azure Blob container of the vault. Veeam
            Backup & Replication takes the name from the vault and ignores this value in requests.
        region_id (str | Unset): ID of the region where the vault storage is located. Veeam Backup & Replication takes
            the region from the vault and ignores this value in requests.
        immutability_enabled (bool | Unset): If `true`, immutability is enabled for the vault storage. Veeam Backup &
            Replication detects this setting and ignores the value in requests.
    """

    folder_name: str
    container_name: str | Unset = UNSET
    region_id: str | Unset = UNSET
    immutability_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        folder_name = self.folder_name

        container_name = self.container_name

        region_id = self.region_id

        immutability_enabled = self.immutability_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "folderName": folder_name,
            }
        )
        if container_name is not UNSET:
            field_dict["containerName"] = container_name
        if region_id is not UNSET:
            field_dict["regionId"] = region_id
        if immutability_enabled is not UNSET:
            field_dict["immutabilityEnabled"] = immutability_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        folder_name = d.pop("folderName")

        container_name = d.pop("containerName", UNSET)

        region_id = d.pop("regionId", UNSET)

        immutability_enabled = d.pop("immutabilityEnabled", UNSET)

        veeam_vault_external_repository_folder_model = cls(
            folder_name=folder_name,
            container_name=container_name,
            region_id=region_id,
            immutability_enabled=immutability_enabled,
        )

        veeam_vault_external_repository_folder_model.additional_properties = d
        return veeam_vault_external_repository_folder_model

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
