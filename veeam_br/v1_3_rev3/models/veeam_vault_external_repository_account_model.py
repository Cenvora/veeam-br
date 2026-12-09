from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VeeamVaultExternalRepositoryAccountModel")


@_attrs_define
class VeeamVaultExternalRepositoryAccountModel:
    """Account settings of the Veeam Data Cloud Vault external repository. The vault provides the storage location and
    credentials.

        Attributes:
            vault_id (str): ID of the Veeam Data Cloud Vault that holds the cloud-native backups.
            vault_name (str | Unset): Veeam Data Cloud Vault name.
            backup_appliance_id (str | Unset): ID of the backup appliance that hosts the repository. To add another external
                repository on the same backup appliance, specify this value in the `account.backupApplianceId` property of the
                request. The response does not contain the property if the repository is not linked to a backup appliance, for
                example, if the repository was added to the backup server without a backup appliance, or if the backup appliance
                was removed or has not synchronized the repository yet.
            gateway_server_id (UUID | Unset): ID of the gateway server used to access the object storage. If the response
                does not contain the property, the backup server acts as the gateway server.
            s_3_vpc_endpoint_id (str | Unset): ID of the Amazon S3 VPC endpoint (`vpce-...`) that the backup appliance uses
                to access the vault bucket. The property applies only to Veeam Data Cloud Vault for AWS. The response does not
                contain the property for Veeam Data Cloud Vault for Azure or if no endpoint was specified.
    """

    vault_id: str
    vault_name: str | Unset = UNSET
    backup_appliance_id: str | Unset = UNSET
    gateway_server_id: UUID | Unset = UNSET
    s_3_vpc_endpoint_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vault_id = self.vault_id

        vault_name = self.vault_name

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
        if vault_name is not UNSET:
            field_dict["vaultName"] = vault_name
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

        vault_name = d.pop("vaultName", UNSET)

        backup_appliance_id = d.pop("backupApplianceId", UNSET)

        _gateway_server_id = d.pop("gatewayServerId", UNSET)
        gateway_server_id: UUID | Unset
        if isinstance(_gateway_server_id, Unset):
            gateway_server_id = UNSET
        else:
            gateway_server_id = UUID(_gateway_server_id)

        s_3_vpc_endpoint_id = d.pop("s3VpcEndpointId", UNSET)

        veeam_vault_external_repository_account_model = cls(
            vault_id=vault_id,
            vault_name=vault_name,
            backup_appliance_id=backup_appliance_id,
            gateway_server_id=gateway_server_id,
            s_3_vpc_endpoint_id=s_3_vpc_endpoint_id,
        )

        veeam_vault_external_repository_account_model.additional_properties = d
        return veeam_vault_external_repository_account_model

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
