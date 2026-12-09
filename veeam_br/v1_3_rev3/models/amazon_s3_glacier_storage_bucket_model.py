from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_amazon_s3_glacier_storage_class import EAmazonS3GlacierStorageClass
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_storage_immutability_model import (
        ObjectStorageImmutabilityModel,
    )


T = TypeVar("T", bound="AmazonS3GlacierStorageBucketModel")


@_attrs_define
class AmazonS3GlacierStorageBucketModel:
    """Amazon S3 Glacier bucket where backup data is stored.

    Attributes:
        region_id (str): ID of a region where the Amazon S3 bucket is located.
        bucket_name (str): Name of an Amazon S3 Glacier bucket.
        folder_name (str): Name of the folder to which the object storage repository is mapped.
        immutability (ObjectStorageImmutabilityModel | Unset): Object storage immutability.
        storage_class (EAmazonS3GlacierStorageClass | Unset): Storage class used for the Amazon S3 Glacier archive
            repository.
    """

    region_id: str
    bucket_name: str
    folder_name: str
    immutability: ObjectStorageImmutabilityModel | Unset = UNSET
    storage_class: EAmazonS3GlacierStorageClass | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        region_id = self.region_id

        bucket_name = self.bucket_name

        folder_name = self.folder_name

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
                "regionId": region_id,
                "bucketName": bucket_name,
                "folderName": folder_name,
            }
        )
        if immutability is not UNSET:
            field_dict["immutability"] = immutability
        if storage_class is not UNSET:
            field_dict["storageClass"] = storage_class

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_storage_immutability_model import (
            ObjectStorageImmutabilityModel,
        )

        d = dict(src_dict)
        region_id = d.pop("regionId")

        bucket_name = d.pop("bucketName")

        folder_name = d.pop("folderName")

        _immutability = d.pop("immutability", UNSET)
        immutability: ObjectStorageImmutabilityModel | Unset
        if isinstance(_immutability, Unset):
            immutability = UNSET
        else:
            immutability = ObjectStorageImmutabilityModel.from_dict(_immutability)

        _storage_class = d.pop("storageClass", UNSET)
        storage_class: EAmazonS3GlacierStorageClass | Unset
        if isinstance(_storage_class, Unset):
            storage_class = UNSET
        else:
            storage_class = EAmazonS3GlacierStorageClass(_storage_class)

        amazon_s3_glacier_storage_bucket_model = cls(
            region_id=region_id,
            bucket_name=bucket_name,
            folder_name=folder_name,
            immutability=immutability,
            storage_class=storage_class,
        )

        amazon_s3_glacier_storage_bucket_model.additional_properties = d
        return amazon_s3_glacier_storage_bucket_model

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
