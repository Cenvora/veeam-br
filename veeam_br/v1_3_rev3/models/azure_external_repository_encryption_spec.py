from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureExternalRepositoryEncryptionSpec")


@_attrs_define
class AzureExternalRepositoryEncryptionSpec:
    """Encryption settings of the Microsoft Azure Blob external repository.

    Attributes:
        is_enabled (bool): If `true`, Veeam Backup & Replication decrypts the encrypted backups.
        encryption_password_id (UUID | Unset): ID of the encryption password used to decrypt password-encrypted backups.
            Required if `isEnabled` is `true` and the backups are encrypted with a password. To get the ID, run the [Get All
            Encryption Passwords](Encryption#operation/GetAllEncryptionPasswords) request.
        use_key_vault_encryption (bool | Unset): If `true`, decryption uses the Azure Key Vault key of the specified
            subscription.
        azure_subscription_id (UUID | Unset): ID of the Microsoft Azure subscription whose Key Vault key is used for
            decryption. Required if `useKeyVaultEncryption` is `true`. To get the ID, run the [Get All Cloud
            Credentials](Credentials#operation/GetAllCloudCreds) request.
        key_vault_id (str | Unset): ID of the Azure Key Vault that holds the encryption key. If you add a repository
            with `useKeyVaultEncryption` set to `true`, specify this property together with the `keyVaultKeyUri` property.
            If you edit a repository, Veeam Backup & Replication ignores this value.
        key_vault_key_uri (str | Unset): URI of the Azure Key Vault key used to encrypt the repository. If you add a
            repository with `useKeyVaultEncryption` set to `true`, specify this property together with the `keyVaultId`
            property. If you edit a repository, Veeam Backup & Replication ignores this value.
    """

    is_enabled: bool
    encryption_password_id: UUID | Unset = UNSET
    use_key_vault_encryption: bool | Unset = UNSET
    azure_subscription_id: UUID | Unset = UNSET
    key_vault_id: str | Unset = UNSET
    key_vault_key_uri: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        encryption_password_id: str | Unset = UNSET
        if not isinstance(self.encryption_password_id, Unset):
            encryption_password_id = str(self.encryption_password_id)

        use_key_vault_encryption = self.use_key_vault_encryption

        azure_subscription_id: str | Unset = UNSET
        if not isinstance(self.azure_subscription_id, Unset):
            azure_subscription_id = str(self.azure_subscription_id)

        key_vault_id = self.key_vault_id

        key_vault_key_uri = self.key_vault_key_uri

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
            }
        )
        if encryption_password_id is not UNSET:
            field_dict["encryptionPasswordId"] = encryption_password_id
        if use_key_vault_encryption is not UNSET:
            field_dict["useKeyVaultEncryption"] = use_key_vault_encryption
        if azure_subscription_id is not UNSET:
            field_dict["azureSubscriptionId"] = azure_subscription_id
        if key_vault_id is not UNSET:
            field_dict["keyVaultId"] = key_vault_id
        if key_vault_key_uri is not UNSET:
            field_dict["keyVaultKeyUri"] = key_vault_key_uri

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        _encryption_password_id = d.pop("encryptionPasswordId", UNSET)
        encryption_password_id: UUID | Unset
        if isinstance(_encryption_password_id, Unset):
            encryption_password_id = UNSET
        else:
            encryption_password_id = UUID(_encryption_password_id)

        use_key_vault_encryption = d.pop("useKeyVaultEncryption", UNSET)

        _azure_subscription_id = d.pop("azureSubscriptionId", UNSET)
        azure_subscription_id: UUID | Unset
        if isinstance(_azure_subscription_id, Unset):
            azure_subscription_id = UNSET
        else:
            azure_subscription_id = UUID(_azure_subscription_id)

        key_vault_id = d.pop("keyVaultId", UNSET)

        key_vault_key_uri = d.pop("keyVaultKeyUri", UNSET)

        azure_external_repository_encryption_spec = cls(
            is_enabled=is_enabled,
            encryption_password_id=encryption_password_id,
            use_key_vault_encryption=use_key_vault_encryption,
            azure_subscription_id=azure_subscription_id,
            key_vault_id=key_vault_id,
            key_vault_key_uri=key_vault_key_uri,
        )

        azure_external_repository_encryption_spec.additional_properties = d
        return azure_external_repository_encryption_spec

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
