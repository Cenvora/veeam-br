from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.google_cloud_external_repository_account_spec import (
        GoogleCloudExternalRepositoryAccountSpec,
    )
    from ..models.google_cloud_external_repository_bucket_model import (
        GoogleCloudExternalRepositoryBucketModel,
    )
    from ..models.google_cloud_external_repository_encryption_model import (
        GoogleCloudExternalRepositoryEncryptionModel,
    )
    from ..models.mount_servers_settings_model import MountServersSettingsModel


T = TypeVar("T", bound="GoogleCloudExternalRepositorySpec")


@_attrs_define
class GoogleCloudExternalRepositorySpec:
    """Google Cloud Storage external repository settings.

    Attributes:
        name (str): External repository name.
        type_ (ERepositoryType): Repository type.
        account (GoogleCloudExternalRepositoryAccountSpec): Account settings of the Google Cloud Storage external
            repository.
        bucket (GoogleCloudExternalRepositoryBucketModel): Bucket settings of the Google Cloud Storage external
            repository.
        description (str | Unset): External repository description.
        encryption (GoogleCloudExternalRepositoryEncryptionModel | Unset): Encryption settings of the Google Cloud
            Storage external repository.
        mount_server (MountServersSettingsModel | Unset): Mount server settings.
    """

    name: str
    type_: ERepositoryType
    account: GoogleCloudExternalRepositoryAccountSpec
    bucket: GoogleCloudExternalRepositoryBucketModel
    description: str | Unset = UNSET
    encryption: GoogleCloudExternalRepositoryEncryptionModel | Unset = UNSET
    mount_server: MountServersSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        account = self.account.to_dict()

        bucket = self.bucket.to_dict()

        description = self.description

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
                "name": name,
                "type": type_,
                "account": account,
                "bucket": bucket,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if mount_server is not UNSET:
            field_dict["mountServer"] = mount_server

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.google_cloud_external_repository_account_spec import (
            GoogleCloudExternalRepositoryAccountSpec,
        )
        from ..models.google_cloud_external_repository_bucket_model import (
            GoogleCloudExternalRepositoryBucketModel,
        )
        from ..models.google_cloud_external_repository_encryption_model import (
            GoogleCloudExternalRepositoryEncryptionModel,
        )
        from ..models.mount_servers_settings_model import MountServersSettingsModel

        d = dict(src_dict)
        name = d.pop("name")

        type_ = ERepositoryType(d.pop("type"))

        account = GoogleCloudExternalRepositoryAccountSpec.from_dict(d.pop("account"))

        bucket = GoogleCloudExternalRepositoryBucketModel.from_dict(d.pop("bucket"))

        description = d.pop("description", UNSET)

        _encryption = d.pop("encryption", UNSET)
        encryption: GoogleCloudExternalRepositoryEncryptionModel | Unset
        if isinstance(_encryption, Unset):
            encryption = UNSET
        else:
            encryption = GoogleCloudExternalRepositoryEncryptionModel.from_dict(
                _encryption
            )

        _mount_server = d.pop("mountServer", UNSET)
        mount_server: MountServersSettingsModel | Unset
        if isinstance(_mount_server, Unset):
            mount_server = UNSET
        else:
            mount_server = MountServersSettingsModel.from_dict(_mount_server)

        google_cloud_external_repository_spec = cls(
            name=name,
            type_=type_,
            account=account,
            bucket=bucket,
            description=description,
            encryption=encryption,
            mount_server=mount_server,
        )

        google_cloud_external_repository_spec.additional_properties = d
        return google_cloud_external_repository_spec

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
