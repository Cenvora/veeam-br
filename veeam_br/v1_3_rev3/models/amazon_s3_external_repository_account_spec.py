from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_amazon_region_type import EAmazonRegionType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AmazonS3ExternalRepositoryAccountSpec")


@_attrs_define
class AmazonS3ExternalRepositoryAccountSpec:
    """Account settings of the Amazon S3 external repository.

    Attributes:
        credentials_id (UUID): ID of the cloud credentials record used to access the object storage. To get the ID, run
            the [Get All Cloud Credentials](Credentials#operation/GetAllCloudCreds) request.
        region_type (EAmazonRegionType): AWS region type.
        backup_appliance_id (str | Unset): ID of the backup appliance that creates the repository. Required if you add a
            repository. If you edit a repository, Veeam Backup & Replication ignores this value. To get the ID, run the [Get
            All External Repositories](External-Repositories#operation/GetAllExternalRepositories) request and check the
            `account.backupApplianceId` property of a repository hosted on the same backup appliance.
        service_account_id (UUID | Unset): ID of the cloud account that is registered on the backup appliance and that
            the appliance uses to access the object storage. Required if you add a repository. If you edit a repository,
            Veeam Backup & Replication ignores this value.
        gateway_server_id (UUID | Unset): ID of the gateway server used to access the object storage. If you do not
            specify the gateway server, Veeam Backup & Replication uses the backup server. To get the ID, run the [Get All
            Servers](Managed-Servers#operation/GetAllManagedServers) request.
        s_3_vpc_endpoint_id (str | Unset): ID of the Amazon S3 VPC endpoint (`vpce-...`) that the backup appliance uses
            to access the bucket. Required if the backup appliance runs in full private mode. In other modes, the property
            is optional, and the backup appliance uses the endpoint if you specify it. Veeam Backup & Replication uses the
            property only when you add a repository. If you edit a repository, Veeam Backup & Replication ignores this
            value.
    """

    credentials_id: UUID
    region_type: EAmazonRegionType
    backup_appliance_id: str | Unset = UNSET
    service_account_id: UUID | Unset = UNSET
    gateway_server_id: UUID | Unset = UNSET
    s_3_vpc_endpoint_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credentials_id = str(self.credentials_id)

        region_type = self.region_type.value

        backup_appliance_id = self.backup_appliance_id

        service_account_id: str | Unset = UNSET
        if not isinstance(self.service_account_id, Unset):
            service_account_id = str(self.service_account_id)

        gateway_server_id: str | Unset = UNSET
        if not isinstance(self.gateway_server_id, Unset):
            gateway_server_id = str(self.gateway_server_id)

        s_3_vpc_endpoint_id = self.s_3_vpc_endpoint_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentialsId": credentials_id,
                "regionType": region_type,
            }
        )
        if backup_appliance_id is not UNSET:
            field_dict["backupApplianceId"] = backup_appliance_id
        if service_account_id is not UNSET:
            field_dict["serviceAccountId"] = service_account_id
        if gateway_server_id is not UNSET:
            field_dict["gatewayServerId"] = gateway_server_id
        if s_3_vpc_endpoint_id is not UNSET:
            field_dict["s3VpcEndpointId"] = s_3_vpc_endpoint_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        credentials_id = UUID(d.pop("credentialsId"))

        region_type = EAmazonRegionType(d.pop("regionType"))

        backup_appliance_id = d.pop("backupApplianceId", UNSET)

        _service_account_id = d.pop("serviceAccountId", UNSET)
        service_account_id: UUID | Unset
        if isinstance(_service_account_id, Unset):
            service_account_id = UNSET
        else:
            service_account_id = UUID(_service_account_id)

        _gateway_server_id = d.pop("gatewayServerId", UNSET)
        gateway_server_id: UUID | Unset
        if isinstance(_gateway_server_id, Unset):
            gateway_server_id = UNSET
        else:
            gateway_server_id = UUID(_gateway_server_id)

        s_3_vpc_endpoint_id = d.pop("s3VpcEndpointId", UNSET)

        amazon_s3_external_repository_account_spec = cls(
            credentials_id=credentials_id,
            region_type=region_type,
            backup_appliance_id=backup_appliance_id,
            service_account_id=service_account_id,
            gateway_server_id=gateway_server_id,
            s_3_vpc_endpoint_id=s_3_vpc_endpoint_id,
        )

        amazon_s3_external_repository_account_spec.additional_properties = d
        return amazon_s3_external_repository_account_spec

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
