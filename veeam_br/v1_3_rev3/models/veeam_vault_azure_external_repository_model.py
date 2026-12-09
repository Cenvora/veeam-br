from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mount_servers_settings_model import MountServersSettingsModel
    from ..models.veeam_vault_external_repository_account_model import (
        VeeamVaultExternalRepositoryAccountModel,
    )
    from ..models.veeam_vault_external_repository_encryption_model import (
        VeeamVaultExternalRepositoryEncryptionModel,
    )
    from ..models.veeam_vault_external_repository_folder_model import (
        VeeamVaultExternalRepositoryFolderModel,
    )


T = TypeVar("T", bound="VeeamVaultAzureExternalRepositoryModel")


@_attrs_define
class VeeamVaultAzureExternalRepositoryModel:
    """Veeam Data Cloud Vault for Azure external repository.

    Attributes:
        id (UUID): External repository ID.
        name (str): External repository name.
        type_ (ERepositoryType): Repository type.
        account (VeeamVaultExternalRepositoryAccountModel): Account settings of the Veeam Data Cloud Vault external
            repository. The vault provides the storage location and credentials.
        folder (VeeamVaultExternalRepositoryFolderModel): Folder settings of the Veeam Data Cloud Vault external
            repository.
        description (str | Unset): External repository description.
        path (str | Unset): Path to the external repository. The path format depends on the repository type.

            | Repository Type | Path Format |
            |---|---|
            | `AmazonS3External`, `AmazonS3GlacierExternal`, `VeeamDataCloudVaultAwsExternal` |
            `amazonS3://{bucket}/Veeam/Backup/{folder}` |
            | `AzureStorageExternal`, `AzureArchiveStorageExternal`, `VeeamDataCloudVaultAzureExternal` |
            `azureBlob://{storage account}/{container}/Veeam/Backup/{folder}` |
            | `GoogleCloudStorageExternal`, `GoogleArchiveStorageExternal` | `googleCS://{bucket}/Veeam/Backup/{folder}` |
        encryption (VeeamVaultExternalRepositoryEncryptionModel | Unset): Encryption settings of the Veeam Data Cloud
            Vault external repository. Veeam Data Cloud Vault manages the storage encryption keys, so the repository
            supports only password encryption.
        mount_server (MountServersSettingsModel | Unset): Mount server settings.
    """

    id: UUID
    name: str
    type_: ERepositoryType
    account: VeeamVaultExternalRepositoryAccountModel
    folder: VeeamVaultExternalRepositoryFolderModel
    description: str | Unset = UNSET
    path: str | Unset = UNSET
    encryption: VeeamVaultExternalRepositoryEncryptionModel | Unset = UNSET
    mount_server: MountServersSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        account = self.account.to_dict()

        folder = self.folder.to_dict()

        description = self.description

        path = self.path

        encryption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.to_dict()

        mount_server: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mount_server, Unset):
            mount_server = self.mount_server.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
                "account": account,
                "folder": folder,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if path is not UNSET:
            field_dict["path"] = path
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if mount_server is not UNSET:
            field_dict["mountServer"] = mount_server

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mount_servers_settings_model import MountServersSettingsModel
        from ..models.veeam_vault_external_repository_account_model import (
            VeeamVaultExternalRepositoryAccountModel,
        )
        from ..models.veeam_vault_external_repository_encryption_model import (
            VeeamVaultExternalRepositoryEncryptionModel,
        )
        from ..models.veeam_vault_external_repository_folder_model import (
            VeeamVaultExternalRepositoryFolderModel,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = ERepositoryType(d.pop("type"))

        account = VeeamVaultExternalRepositoryAccountModel.from_dict(d.pop("account"))

        folder = VeeamVaultExternalRepositoryFolderModel.from_dict(d.pop("folder"))

        description = d.pop("description", UNSET)

        path = d.pop("path", UNSET)

        _encryption = d.pop("encryption", UNSET)
        encryption: VeeamVaultExternalRepositoryEncryptionModel | Unset
        if isinstance(_encryption, Unset):
            encryption = UNSET
        else:
            encryption = VeeamVaultExternalRepositoryEncryptionModel.from_dict(
                _encryption
            )

        _mount_server = d.pop("mountServer", UNSET)
        mount_server: MountServersSettingsModel | Unset
        if isinstance(_mount_server, Unset):
            mount_server = UNSET
        else:
            mount_server = MountServersSettingsModel.from_dict(_mount_server)

        veeam_vault_azure_external_repository_model = cls(
            id=id,
            name=name,
            type_=type_,
            account=account,
            folder=folder,
            description=description,
            path=path,
            encryption=encryption,
            mount_server=mount_server,
        )

        veeam_vault_azure_external_repository_model.additional_properties = d
        return veeam_vault_azure_external_repository_model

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
