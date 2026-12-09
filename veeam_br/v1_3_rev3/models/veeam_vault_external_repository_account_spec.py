from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VeeamVaultExternalRepositoryAccountSpec")


@_attrs_define
class VeeamVaultExternalRepositoryAccountSpec:
    """Account settings of the Veeam Data Cloud Vault external repository. The vault provides the storage location and
    credentials, so you specify only the vault and the backup appliance.

        Attributes:
            vault_id (str): ID of the Veeam Data Cloud Vault that holds the cloud-native backups. To get the ID, run the
                [Get Cloud Hierarchy](Cloud-Browser#operation/BrowseCloudEntity) request for the `VeeamDataCloudVault` service
                type and use the `vaultId` value of the vault.
            backup_appliance_id (str | Unset): ID of the backup appliance that creates the repository. Required if you add a
                repository. If you edit a repository, Veeam Backup & Replication ignores this value. To get the ID, run the [Get
                All External Repositories](External-Repositories#operation/GetAllExternalRepositories) request and check the
                `account.backupApplianceId` property of a repository hosted on the same backup appliance.
            gateway_server_id (UUID | Unset): ID of the gateway server used to access the object storage. If you do not
                specify the gateway server, Veeam Backup & Replication uses the backup server. To get the ID, run the [Get All
                Servers](Managed-Servers#operation/GetAllManagedServers) request.
            s_3_vpc_endpoint_id (str | Unset): ID of the Amazon S3 VPC endpoint (`vpce-...`) that the backup appliance in
                full private mode uses to access the vault bucket. Required if the backup appliance runs in full private mode.
                The property applies only to Veeam Data Cloud Vault for AWS. If you edit a repository, Veeam Backup &
                Replication ignores this value.
    """

    vault_id: str
    backup_appliance_id: str | Unset = UNSET
    gateway_server_id: UUID | Unset = UNSET
    s_3_vpc_endpoint_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vault_id = self.vault_id

        backup_appliance_id = self.backup_appliance_id

        gateway_server_id: str | Unset = UNSET
        if not isinstance(self.gateway_server_id, Unset):
            gateway_server_id = str(self.gateway_server_id)

        s_3_vpc_endpoint_id = self.s_3_vpc_endpoint_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vaultId": vault_id,
            }
        )
        if backup_appliance_id is not UNSET:
            field_dict["backupApplianceId"] = backup_appliance_id
        if gateway_server_id is not UNSET:
            field_dict["gatewayServerId"] = gateway_server_id
        if s_3_vpc_endpoint_id is not UNSET:
            field_dict["s3VpcEndpointId"] = s_3_vpc_endpoint_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vault_id = d.pop("vaultId")

        backup_appliance_id = d.pop("backupApplianceId", UNSET)

        _gateway_server_id = d.pop("gatewayServerId", UNSET)
        gateway_server_id: UUID | Unset
        if isinstance(_gateway_server_id, Unset):
            gateway_server_id = UNSET
        else:
            gateway_server_id = UUID(_gateway_server_id)

        s_3_vpc_endpoint_id = d.pop("s3VpcEndpointId", UNSET)

        veeam_vault_external_repository_account_spec = cls(
            vault_id=vault_id,
            backup_appliance_id=backup_appliance_id,
            gateway_server_id=gateway_server_id,
            s_3_vpc_endpoint_id=s_3_vpc_endpoint_id,
        )

        veeam_vault_external_repository_account_spec.additional_properties = d
        return veeam_vault_external_repository_account_spec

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
