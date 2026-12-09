from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cloud_service_type import ECloudServiceType
from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureExternalRepositoryNewFolderSpec")


@_attrs_define
class AzureExternalRepositoryNewFolderSpec:
    """Settings for creating a Microsoft Azure Blob folder that holds Veeam Backup for Microsoft Azure repository data.

    Attributes:
        credentials_id (UUID): ID of the cloud credentials record used to access the object storage. To get the ID, run
            the [Get All Cloud Credentials](Credentials#operation/GetAllCloudCreds) request.
        service_type (ECloudServiceType): Type of cloud service.
        new_folder_name (str): Name of the new folder.
        region_id (str): ID of the Microsoft Azure region where the container is located.
        container_name (str): Name of the Microsoft Azure Blob container in which Veeam Backup & Replication creates the
            folder.
        gateway_server_id (UUID | Unset): ID of the gateway server used to access the object storage. If you do not
            specify the gateway server, Veeam Backup & Replication uses the backup server. To get the ID, run the [Get All
            Servers](Managed-Servers#operation/GetAllManagedServers) request.
        repository_type (ERepositoryType | Unset): Repository type.
    """

    credentials_id: UUID
    service_type: ECloudServiceType
    new_folder_name: str
    region_id: str
    container_name: str
    gateway_server_id: UUID | Unset = UNSET
    repository_type: ERepositoryType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credentials_id = str(self.credentials_id)

        service_type = self.service_type.value

        new_folder_name = self.new_folder_name

        region_id = self.region_id

        container_name = self.container_name

        gateway_server_id: str | Unset = UNSET
        if not isinstance(self.gateway_server_id, Unset):
            gateway_server_id = str(self.gateway_server_id)

        repository_type: str | Unset = UNSET
        if not isinstance(self.repository_type, Unset):
            repository_type = self.repository_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentialsId": credentials_id,
                "serviceType": service_type,
                "newFolderName": new_folder_name,
                "regionId": region_id,
                "containerName": container_name,
            }
        )
        if gateway_server_id is not UNSET:
            field_dict["gatewayServerId"] = gateway_server_id
        if repository_type is not UNSET:
            field_dict["repositoryType"] = repository_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credentials_id = UUID(d.pop("credentialsId"))

        service_type = ECloudServiceType(d.pop("serviceType"))

        new_folder_name = d.pop("newFolderName")

        region_id = d.pop("regionId")

        container_name = d.pop("containerName")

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

        azure_external_repository_new_folder_spec = cls(
            credentials_id=credentials_id,
            service_type=service_type,
            new_folder_name=new_folder_name,
            region_id=region_id,
            container_name=container_name,
            gateway_server_id=gateway_server_id,
            repository_type=repository_type,
        )

        azure_external_repository_new_folder_spec.additional_properties = d
        return azure_external_repository_new_folder_spec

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
