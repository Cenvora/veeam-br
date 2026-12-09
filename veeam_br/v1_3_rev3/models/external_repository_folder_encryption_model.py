from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_external_repository_folder_encryption_type import (
    EExternalRepositoryFolderEncryptionType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExternalRepositoryFolderEncryptionModel")


@_attrs_define
class ExternalRepositoryFolderEncryptionModel:
    """Encryption detected on the repository stored in the folder. The response does not contain this object if Veeam
    Backup & Replication cannot determine the encryption state, that is, if the folder has no client record or has more
    than one. Veeam Backup & Replication cannot tell an unencrypted repository from an undetermined one, so it never
    returns `Disabled` and omits the object instead.

        Attributes:
            type_ (EExternalRepositoryFolderEncryptionType): Type of encryption detected on a public cloud repository.

                | Enum Value | Description |
                |---|---|
                | Disabled | Reserved for future use. The response does not contain this value. |
                | Password | The repository is encrypted with a Veeam encryption password. |
                | Kms | The repository is encrypted with an AWS KMS customer-managed key. |
                | KeyVault | The repository is encrypted with an Azure Key Vault key. |
            password_hint (str | Unset): Hint for the password that encrypts the backups. The response can contain the
                property if `type` is `Password`.
            kms_key_id (str | Unset): ID of the AWS KMS customer-managed key that encrypts the backups. The response
                contains the property if `type` is `Kms`.
            kms_key_display_name (str | Unset): Display name or alias of the AWS KMS customer-managed key. If the display
                name cannot be resolved, the property contains the key ID.
            key_vault_key_id (str | Unset): ID of the Azure Key Vault key that encrypts the backups. The response can
                contain the property if `type` is `KeyVault`.
            key_vault_id (str | Unset): ID of the Azure Key Vault that stores the encryption key. The response can contain
                the property if `type` is `KeyVault`.
            azure_subscription_id (str | Unset): ID of the Microsoft Azure subscription that owns the key vault. The
                response can contain the property if `type` is `KeyVault`.
    """

    type_: EExternalRepositoryFolderEncryptionType
    password_hint: str | Unset = UNSET
    kms_key_id: str | Unset = UNSET
    kms_key_display_name: str | Unset = UNSET
    key_vault_key_id: str | Unset = UNSET
    key_vault_id: str | Unset = UNSET
    azure_subscription_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        password_hint = self.password_hint

        kms_key_id = self.kms_key_id

        kms_key_display_name = self.kms_key_display_name

        key_vault_key_id = self.key_vault_key_id

        key_vault_id = self.key_vault_id

        azure_subscription_id = self.azure_subscription_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if password_hint is not UNSET:
            field_dict["passwordHint"] = password_hint
        if kms_key_id is not UNSET:
            field_dict["kmsKeyId"] = kms_key_id
        if kms_key_display_name is not UNSET:
            field_dict["kmsKeyDisplayName"] = kms_key_display_name
        if key_vault_key_id is not UNSET:
            field_dict["keyVaultKeyId"] = key_vault_key_id
        if key_vault_id is not UNSET:
            field_dict["keyVaultId"] = key_vault_id
        if azure_subscription_id is not UNSET:
            field_dict["azureSubscriptionId"] = azure_subscription_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = EExternalRepositoryFolderEncryptionType(d.pop("type"))

        password_hint = d.pop("passwordHint", UNSET)

        kms_key_id = d.pop("kmsKeyId", UNSET)

        kms_key_display_name = d.pop("kmsKeyDisplayName", UNSET)

        key_vault_key_id = d.pop("keyVaultKeyId", UNSET)

        key_vault_id = d.pop("keyVaultId", UNSET)

        azure_subscription_id = d.pop("azureSubscriptionId", UNSET)

        external_repository_folder_encryption_model = cls(
            type_=type_,
            password_hint=password_hint,
            kms_key_id=kms_key_id,
            kms_key_display_name=kms_key_display_name,
            key_vault_key_id=key_vault_key_id,
            key_vault_id=key_vault_id,
            azure_subscription_id=azure_subscription_id,
        )

        external_repository_folder_encryption_model.additional_properties = d
        return external_repository_folder_encryption_model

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
