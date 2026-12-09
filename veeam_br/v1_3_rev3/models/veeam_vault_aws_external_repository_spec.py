from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mount_servers_settings_model import MountServersSettingsModel
    from ..models.veeam_vault_external_repository_account_spec import (
        VeeamVaultExternalRepositoryAccountSpec,
    )
    from ..models.veeam_vault_external_repository_encryption_model import (
        VeeamVaultExternalRepositoryEncryptionModel,
    )
    from ..models.veeam_vault_external_repository_folder_model import (
        VeeamVaultExternalRepositoryFolderModel,
    )


T = TypeVar("T", bound="VeeamVaultAwsExternalRepositorySpec")


@_attrs_define
class VeeamVaultAwsExternalRepositorySpec:
    """Veeam Data Cloud Vault for AWS external repository settings.

    Attributes:
        name (str): External repository name.
        type_ (ERepositoryType): Repository type.
        account (VeeamVaultExternalRepositoryAccountSpec): Account settings of the Veeam Data Cloud Vault external
            repository. The vault provides the storage location and credentials, so you specify only the vault and the
            backup appliance.
        folder (VeeamVaultExternalRepositoryFolderModel): Folder settings of the Veeam Data Cloud Vault external
            repository.
        description (str | Unset): External repository description.
        encryption (VeeamVaultExternalRepositoryEncryptionModel | Unset): Encryption settings of the Veeam Data Cloud
            Vault external repository. Veeam Data Cloud Vault manages the storage encryption keys, so the repository
            supports only password encryption.
        mount_server (MountServersSettingsModel | Unset): Mount server settings.
        force_replace_vault_role (bool | Unset): If `true`, the IAM role of the backup appliance replaces the role that
            is already assigned to the vault. If `false`, Veeam Backup & Replication rejects a vault that is bound to
            another installation.
    """

    name: str
    type_: ERepositoryType
    account: VeeamVaultExternalRepositoryAccountSpec
    folder: VeeamVaultExternalRepositoryFolderModel
    description: str | Unset = UNSET
    encryption: VeeamVaultExternalRepositoryEncryptionModel | Unset = UNSET
    mount_server: MountServersSettingsModel | Unset = UNSET
    force_replace_vault_role: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        account = self.account.to_dict()

        folder = self.folder.to_dict()

        description = self.description

        encryption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.to_dict()

        mount_server: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mount_server, Unset):
            mount_server = self.mount_server.to_dict()

        force_replace_vault_role = self.force_replace_vault_role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
                "account": account,
                "folder": folder,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if mount_server is not UNSET:
            field_dict["mountServer"] = mount_server
        if force_replace_vault_role is not UNSET:
            field_dict["forceReplaceVaultRole"] = force_replace_vault_role

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mount_servers_settings_model import MountServersSettingsModel
        from ..models.veeam_vault_external_repository_account_spec import (
            VeeamVaultExternalRepositoryAccountSpec,
        )
        from ..models.veeam_vault_external_repository_encryption_model import (
            VeeamVaultExternalRepositoryEncryptionModel,
        )
        from ..models.veeam_vault_external_repository_folder_model import (
            VeeamVaultExternalRepositoryFolderModel,
        )

        d = dict(src_dict)
        name = d.pop("name")

        type_ = ERepositoryType(d.pop("type"))

        account = VeeamVaultExternalRepositoryAccountSpec.from_dict(d.pop("account"))

        folder = VeeamVaultExternalRepositoryFolderModel.from_dict(d.pop("folder"))

        description = d.pop("description", UNSET)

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

        force_replace_vault_role = d.pop("forceReplaceVaultRole", UNSET)

        veeam_vault_aws_external_repository_spec = cls(
            name=name,
            type_=type_,
            account=account,
            folder=folder,
            description=description,
            encryption=encryption,
            mount_server=mount_server,
            force_replace_vault_role=force_replace_vault_role,
        )

        veeam_vault_aws_external_repository_spec.additional_properties = d
        return veeam_vault_aws_external_repository_spec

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
