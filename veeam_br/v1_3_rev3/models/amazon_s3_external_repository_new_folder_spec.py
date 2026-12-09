from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_amazon_region_type import EAmazonRegionType
from ..models.e_aws_repository_storage_class import EAwsRepositoryStorageClass
from ..models.e_cloud_service_type import ECloudServiceType
from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AmazonS3ExternalRepositoryNewFolderSpec")


@_attrs_define
class AmazonS3ExternalRepositoryNewFolderSpec:
    """Settings for creating an Amazon S3 folder that holds Veeam Backup for AWS repository data.

    Attributes:
        credentials_id (UUID): ID of the cloud credentials record used to access the object storage. To get the ID, run
            the [Get All Cloud Credentials](Credentials#operation/GetAllCloudCreds) request.
        service_type (ECloudServiceType): Type of cloud service.
        new_folder_name (str): Name of the new folder.
        region_type (EAmazonRegionType): AWS region type.
        region_id (str): ID of the AWS region where the bucket is located.
        bucket_name (str): Name of the Amazon S3 bucket in which Veeam Backup & Replication creates the folder.
        gateway_server_id (UUID | Unset): ID of the gateway server used to access the object storage. If you do not
            specify the gateway server, Veeam Backup & Replication uses the backup server. To get the ID, run the [Get All
            Servers](Managed-Servers#operation/GetAllManagedServers) request.
        repository_type (ERepositoryType | Unset): Repository type.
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

    credentials_id: UUID
    service_type: ECloudServiceType
    new_folder_name: str
    region_type: EAmazonRegionType
    region_id: str
    bucket_name: str
    gateway_server_id: UUID | Unset = UNSET
    repository_type: ERepositoryType | Unset = UNSET
    storage_class: EAwsRepositoryStorageClass | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credentials_id = str(self.credentials_id)

        service_type = self.service_type.value

        new_folder_name = self.new_folder_name

        region_type = self.region_type.value

        region_id = self.region_id

        bucket_name = self.bucket_name

        gateway_server_id: str | Unset = UNSET
        if not isinstance(self.gateway_server_id, Unset):
            gateway_server_id = str(self.gateway_server_id)

        repository_type: str | Unset = UNSET
        if not isinstance(self.repository_type, Unset):
            repository_type = self.repository_type.value

        storage_class: str | Unset = UNSET
        if not isinstance(self.storage_class, Unset):
            storage_class = self.storage_class.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentialsId": credentials_id,
                "serviceType": service_type,
                "newFolderName": new_folder_name,
                "regionType": region_type,
                "regionId": region_id,
                "bucketName": bucket_name,
            }
        )
        if gateway_server_id is not UNSET:
            field_dict["gatewayServerId"] = gateway_server_id
        if repository_type is not UNSET:
            field_dict["repositoryType"] = repository_type
        if storage_class is not UNSET:
            field_dict["storageClass"] = storage_class

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credentials_id = UUID(d.pop("credentialsId"))

        service_type = ECloudServiceType(d.pop("serviceType"))

        new_folder_name = d.pop("newFolderName")

        region_type = EAmazonRegionType(d.pop("regionType"))

        region_id = d.pop("regionId")

        bucket_name = d.pop("bucketName")

        _gateway_server_id = d.pop("gatewayServerId", UNSET)
        gateway_server_id: UUID | Unset
        if isinstance(_gateway_server_id, Unset):
            gateway_server_id = UNSET
        else:
            gateway_server_id = UUID(_gateway_server_id)

        _repository_type = d.pop("repositoryType", UNSET)
        repository_type: ERepositoryType | Unset
        if isinstance(_repository_type, Unset):
            repository_type = UNSET
        else:
            repository_type = ERepositoryType(_repository_type)

        _storage_class = d.pop("storageClass", UNSET)
        storage_class: EAwsRepositoryStorageClass | Unset
        if isinstance(_storage_class, Unset):
            storage_class = UNSET
        else:
            storage_class = EAwsRepositoryStorageClass(_storage_class)

        amazon_s3_external_repository_new_folder_spec = cls(
            credentials_id=credentials_id,
            service_type=service_type,
            new_folder_name=new_folder_name,
            region_type=region_type,
            region_id=region_id,
            bucket_name=bucket_name,
            gateway_server_id=gateway_server_id,
            repository_type=repository_type,
            storage_class=storage_class,
        )

        amazon_s3_external_repository_new_folder_spec.additional_properties = d
        return amazon_s3_external_repository_new_folder_spec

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
