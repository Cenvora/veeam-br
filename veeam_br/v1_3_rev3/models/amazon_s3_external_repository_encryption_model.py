from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AmazonS3ExternalRepositoryEncryptionModel")


@_attrs_define
class AmazonS3ExternalRepositoryEncryptionModel:
    """Encryption settings of the Amazon S3 external repository.

    Attributes:
        is_enabled (bool): If `true`, Veeam Backup & Replication decrypts the encrypted backups.
        encryption_password_id (UUID | Unset): ID of the encryption password used to decrypt password-encrypted backups.
            Required if `isEnabled` is `true` and the backups are encrypted with a password. To get the ID, run the [Get All
            Encryption Passwords](Encryption#operation/GetAllEncryptionPasswords) request.
        kms_key_id (str | Unset): Amazon Resource Name (ARN) of the AWS KMS customer-managed key that encrypts the
            repository. If you add a repository with encryption enabled, specify either this property or the
            `encryptionPasswordId` property. For an existing repository, Veeam Backup & Replication detects the key from the
            repository data and returns it in the response.
    """

    is_enabled: bool
    encryption_password_id: UUID | Unset = UNSET
    kms_key_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        encryption_password_id: str | Unset = UNSET
        if not isinstance(self.encryption_password_id, Unset):
            encryption_password_id = str(self.encryption_password_id)

        kms_key_id = self.kms_key_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
            }
        )
        if encryption_password_id is not UNSET:
            field_dict["encryptionPasswordId"] = encryption_password_id
        if kms_key_id is not UNSET:
            field_dict["kmsKeyId"] = kms_key_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        _encryption_password_id = d.pop("encryptionPasswordId", UNSET)
        encryption_password_id: UUID | Unset
        if isinstance(_encryption_password_id, Unset):
            encryption_password_id = UNSET
        else:
            encryption_password_id = UUID(_encryption_password_id)

        kms_key_id = d.pop("kmsKeyId", UNSET)

        amazon_s3_external_repository_encryption_model = cls(
            is_enabled=is_enabled,
            encryption_password_id=encryption_password_id,
            kms_key_id=kms_key_id,
        )

        amazon_s3_external_repository_encryption_model.additional_properties = d
        return amazon_s3_external_repository_encryption_model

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
