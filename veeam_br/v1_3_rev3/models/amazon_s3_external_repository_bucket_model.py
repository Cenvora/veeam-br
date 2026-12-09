from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_aws_repository_storage_class import EAwsRepositoryStorageClass
from ..types import UNSET, Unset

T = TypeVar("T", bound="AmazonS3ExternalRepositoryBucketModel")


@_attrs_define
class AmazonS3ExternalRepositoryBucketModel:
    """Bucket settings of the Amazon S3 external repository.

    Attributes:
        region_id (str): ID of the AWS region where the bucket is located.
        bucket_name (str): Name of the Amazon S3 bucket that stores the cloud-native backups.
        folder_name (str): Name of the folder in the bucket where the cloud-native backups are stored.
        immutability_enabled (bool | Unset): If `true`, immutability (object lock) is enabled for the bucket. Veeam
            Backup & Replication detects this setting and ignores the value in requests.
        storage_class (EAwsRepositoryStorageClass | Unset): Amazon S3 storage class of the repository bucket.

            | Enum Value | Description |
            |---|---|
            | S3 | S3 Standard. Applies to the `AmazonS3External` repository type. If you do not specify a storage class for
            this type, Veeam Backup & Replication uses this one. |
            | InfrequentAccess | S3 Standard-IA. Applies to the `AmazonS3External` repository type. |
            | S3Glacier | S3 Glacier Flexible Retrieval. Applies to the `AmazonS3GlacierExternal` repository type. If you do
            not specify a storage class for this type, Veeam Backup & Replication uses this one. |
            | S3GlacierDeepArchive | S3 Glacier Deep Archive. Applies to the `AmazonS3GlacierExternal` repository type. |

            Veeam Backup & Replication applies the storage class only when you add a repository and ignores it when you edit
            a repository. A storage class that does not apply to the repository type is rejected. The response does not
            contain the storage class if the stored storage class is not in this list or does not apply to the repository
            type.
    """

    region_id: str
    bucket_name: str
    folder_name: str
    immutability_enabled: bool | Unset = UNSET
    storage_class: EAwsRepositoryStorageClass | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        region_id = self.region_id

        bucket_name = self.bucket_name

        folder_name = self.folder_name

        immutability_enabled = self.immutability_enabled

        storage_class: str | Unset = UNSET
        if not isinstance(self.storage_class, Unset):
            storage_class = self.storage_class.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "regionId": region_id,
                "bucketName": bucket_name,
                "folderName": folder_name,
            }
        )
        if immutability_enabled is not UNSET:
            field_dict["immutabilityEnabled"] = immutability_enabled
        if storage_class is not UNSET:
            field_dict["storageClass"] = storage_class

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        region_id = d.pop("regionId")

        bucket_name = d.pop("bucketName")

        folder_name = d.pop("folderName")

        immutability_enabled = d.pop("immutabilityEnabled", UNSET)

        _storage_class = d.pop("storageClass", UNSET)
        storage_class: EAwsRepositoryStorageClass | Unset
        if isinstance(_storage_class, Unset):
            storage_class = UNSET
        else:
            storage_class = EAwsRepositoryStorageClass(_storage_class)

        amazon_s3_external_repository_bucket_model = cls(
            region_id=region_id,
            bucket_name=bucket_name,
            folder_name=folder_name,
            immutability_enabled=immutability_enabled,
            storage_class=storage_class,
        )

        amazon_s3_external_repository_bucket_model.additional_properties = d
        return amazon_s3_external_repository_bucket_model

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
