from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_google_repository_storage_class import EGoogleRepositoryStorageClass
from ..types import UNSET, Unset

T = TypeVar("T", bound="GoogleCloudExternalRepositoryBucketModel")


@_attrs_define
class GoogleCloudExternalRepositoryBucketModel:
    """Bucket settings of the Google Cloud Storage external repository.

    Attributes:
        region_id (str): ID of the Google Cloud region where the bucket is located.
        bucket_name (str): Name of the Google Cloud Storage bucket that stores the cloud-native backups.
        folder_name (str): Name of the folder in the bucket where the cloud-native backups are stored.
        immutability_enabled (bool | Unset): If `true`, immutability is enabled for the bucket. Veeam Backup &
            Replication detects this setting and ignores the value in requests.
        storage_class (EGoogleRepositoryStorageClass | Unset): Google Cloud storage class of the repository bucket.

            | Enum Value | Description |
            |---|---|
            | Standard | Applies to the `GoogleCloudStorageExternal` repository type. If you do not specify a storage class
            for this type, Veeam Backup & Replication uses this one. |
            | Nearline | Applies to the `GoogleCloudStorageExternal` repository type. |
            | Coldline | Not supported. A request that specifies this storage class is rejected. |
            | Archive | Applies to the `GoogleArchiveStorageExternal` repository type. If you do not specify a storage class
            for this type, Veeam Backup & Replication uses this one. |

            Veeam Backup & Replication applies the storage class only when you add a repository and ignores it when you edit
            a repository. A storage class that does not apply to the repository type is rejected. The response does not
            contain the storage class if the storage class is unknown or does not apply to the repository type.
    """

    region_id: str
    bucket_name: str
    folder_name: str
    immutability_enabled: bool | Unset = UNSET
    storage_class: EGoogleRepositoryStorageClass | Unset = UNSET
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
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region_id = d.pop("regionId")

        bucket_name = d.pop("bucketName")

        folder_name = d.pop("folderName")

        immutability_enabled = d.pop("immutabilityEnabled", UNSET)

        _storage_class = d.pop("storageClass", UNSET)
        storage_class: EGoogleRepositoryStorageClass | Unset
        if isinstance(_storage_class, Unset):
            storage_class = UNSET
        else:
            storage_class = EGoogleRepositoryStorageClass(_storage_class)

        google_cloud_external_repository_bucket_model = cls(
            region_id=region_id,
            bucket_name=bucket_name,
            folder_name=folder_name,
            immutability_enabled=immutability_enabled,
            storage_class=storage_class,
        )

        google_cloud_external_repository_bucket_model.additional_properties = d
        return google_cloud_external_repository_bucket_model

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
