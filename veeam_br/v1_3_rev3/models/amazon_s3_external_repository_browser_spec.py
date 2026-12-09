from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_amazon_region_type import EAmazonRegionType
from ..models.e_cloud_service_type import ECloudServiceType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AmazonS3ExternalRepositoryBrowserSpec")


@_attrs_define
class AmazonS3ExternalRepositoryBrowserSpec:
    """Settings for browsing Amazon S3 folders that can be added as external repositories.

    Attributes:
        credentials_id (UUID): ID of the cloud credentials record used to access the object storage. To get the ID, run
            the [Get All Cloud Credentials](Credentials#operation/GetAllCloudCreds) request.
        service_type (ECloudServiceType): Type of cloud service.
        region_type (EAmazonRegionType): AWS region type.
        region_id (str): ID of the AWS region where the bucket is located.
        bucket_name (str): Name of the Amazon S3 bucket in which Veeam Backup & Replication searches for external
            repository folders.
        gateway_server_id (UUID | Unset): ID of the gateway server used to access the object storage. If you do not
            specify the gateway server, Veeam Backup & Replication uses the backup server. To get the ID, run the [Get All
            Servers](Managed-Servers#operation/GetAllManagedServers) request.
    """

    credentials_id: UUID
    service_type: ECloudServiceType
    region_type: EAmazonRegionType
    region_id: str
    bucket_name: str
    gateway_server_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credentials_id = str(self.credentials_id)

        service_type = self.service_type.value

        region_type = self.region_type.value

        region_id = self.region_id

        bucket_name = self.bucket_name

        gateway_server_id: str | Unset = UNSET
        if not isinstance(self.gateway_server_id, Unset):
            gateway_server_id = str(self.gateway_server_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentialsId": credentials_id,
                "serviceType": service_type,
                "regionType": region_type,
                "regionId": region_id,
                "bucketName": bucket_name,
            }
        )
        if gateway_server_id is not UNSET:
            field_dict["gatewayServerId"] = gateway_server_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        credentials_id = UUID(d.pop("credentialsId"))

        service_type = ECloudServiceType(d.pop("serviceType"))

        region_type = EAmazonRegionType(d.pop("regionType"))

        region_id = d.pop("regionId")

        bucket_name = d.pop("bucketName")

        _gateway_server_id = d.pop("gatewayServerId", UNSET)
        gateway_server_id: UUID | Unset
        if isinstance(_gateway_server_id, Unset):
            gateway_server_id = UNSET
        else:
            gateway_server_id = UUID(_gateway_server_id)

        amazon_s3_external_repository_browser_spec = cls(
            credentials_id=credentials_id,
            service_type=service_type,
            region_type=region_type,
            region_id=region_id,
            bucket_name=bucket_name,
            gateway_server_id=gateway_server_id,
        )

        amazon_s3_external_repository_browser_spec.additional_properties = d
        return amazon_s3_external_repository_browser_spec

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
