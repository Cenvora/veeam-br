from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_google_cloud_storage_class import EGoogleCloudStorageClass
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_storage_consumption_limit_model import (
        ObjectStorageConsumptionLimitModel,
    )
    from ..models.object_storage_immutability_model import (
        ObjectStorageImmutabilityModel,
    )


T = TypeVar("T", bound="GoogleCloudStorageBucketModel")


@_attrs_define
class GoogleCloudStorageBucketModel:
    """Google Cloud object storage bucket where backup data is stored.

    Attributes:
        bucket_name (str): Name of a Google Cloud bucket.
        folder_name (str): Name of the folder to which the object storage repository is mapped.
        storage_consumption_limit (ObjectStorageConsumptionLimitModel | Unset): Soft consumption limit for the storage.
            The limit can be exceeded temporarily.
        immutability (ObjectStorageImmutabilityModel | Unset): Object storage immutability.
        storage_class (EGoogleCloudStorageClass | Unset): Storage class of the Google Cloud storage bucket.

            | Enum Value | Description |
            |---|---|
            | Standard | Best suited for frequently accessed backups with short-term retention. If you do not specify the
            storage class when you add or import a repository, Veeam Backup & Replication uses this one. |
            | Nearline | Best suited for infrequently accessed backups stored for at least 30 days. |
            | Coldline | Best suited for rarely accessed backups stored for at least 90 days. |

            If you do not specify the storage class when you edit the repository, the current storage class is kept.
    """

    bucket_name: str
    folder_name: str
    storage_consumption_limit: ObjectStorageConsumptionLimitModel | Unset = UNSET
    immutability: ObjectStorageImmutabilityModel | Unset = UNSET
    storage_class: EGoogleCloudStorageClass | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket_name = self.bucket_name

        folder_name = self.folder_name

        storage_consumption_limit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.storage_consumption_limit, Unset):
            storage_consumption_limit = self.storage_consumption_limit.to_dict()

        immutability: dict[str, Any] | Unset = UNSET
        if not isinstance(self.immutability, Unset):
            immutability = self.immutability.to_dict()

        storage_class: str | Unset = UNSET
        if not isinstance(self.storage_class, Unset):
            storage_class = self.storage_class.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bucketName": bucket_name,
                "folderName": folder_name,
            }
        )
        if storage_consumption_limit is not UNSET:
            field_dict["storageConsumptionLimit"] = storage_consumption_limit
        if immutability is not UNSET:
            field_dict["immutability"] = immutability
        if storage_class is not UNSET:
            field_dict["storageClass"] = storage_class

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_storage_consumption_limit_model import (
            ObjectStorageConsumptionLimitModel,
        )
        from ..models.object_storage_immutability_model import (
            ObjectStorageImmutabilityModel,
        )

        d = dict(src_dict)
        bucket_name = d.pop("bucketName")

        folder_name = d.pop("folderName")

        _storage_consumption_limit = d.pop("storageConsumptionLimit", UNSET)
        storage_consumption_limit: ObjectStorageConsumptionLimitModel | Unset
        if isinstance(_storage_consumption_limit, Unset):
            storage_consumption_limit = UNSET
        else:
            storage_consumption_limit = ObjectStorageConsumptionLimitModel.from_dict(
                _storage_consumption_limit
            )

        _immutability = d.pop("immutability", UNSET)
        immutability: ObjectStorageImmutabilityModel | Unset
        if isinstance(_immutability, Unset):
            immutability = UNSET
        else:
            immutability = ObjectStorageImmutabilityModel.from_dict(_immutability)

        _storage_class = d.pop("storageClass", UNSET)
        storage_class: EGoogleCloudStorageClass | Unset
        if isinstance(_storage_class, Unset):
            storage_class = UNSET
        else:
            storage_class = EGoogleCloudStorageClass(_storage_class)

        google_cloud_storage_bucket_model = cls(
            bucket_name=bucket_name,
            folder_name=folder_name,
            storage_consumption_limit=storage_consumption_limit,
            immutability=immutability,
            storage_class=storage_class,
        )

        google_cloud_storage_bucket_model.additional_properties = d
        return google_cloud_storage_bucket_model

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
