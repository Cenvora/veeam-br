from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GoogleCloudExternalRepositoryAccountModel")


@_attrs_define
class GoogleCloudExternalRepositoryAccountModel:
    """Account settings of the Google Cloud Storage external repository.

    Attributes:
        credentials_id (UUID): ID of the cloud credentials record used to access the object storage. To get the ID, run
            the [Get All Cloud Credentials](Credentials#operation/GetAllCloudCreds) request.
        backup_appliance_id (str | Unset): ID of the backup appliance that hosts the repository. To add another external
            repository on the same backup appliance, specify this value in the `account.backupApplianceId` property of the
            request. The response does not contain the property if the repository is not linked to a backup appliance, for
            example, if the repository was added to the backup server without a backup appliance, or if the backup appliance
            was removed or has not synchronized the repository yet.
        gateway_server_id (UUID | Unset): ID of the gateway server used to access the object storage. If the response
            does not contain the property, the backup server acts as the gateway server.
    """

    credentials_id: UUID
    backup_appliance_id: str | Unset = UNSET
    gateway_server_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credentials_id = str(self.credentials_id)

        backup_appliance_id = self.backup_appliance_id

        gateway_server_id: str | Unset = UNSET
        if not isinstance(self.gateway_server_id, Unset):
            gateway_server_id = str(self.gateway_server_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentialsId": credentials_id,
            }
        )
        if backup_appliance_id is not UNSET:
            field_dict["backupApplianceId"] = backup_appliance_id
        if gateway_server_id is not UNSET:
            field_dict["gatewayServerId"] = gateway_server_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credentials_id = UUID(d.pop("credentialsId"))

        backup_appliance_id = d.pop("backupApplianceId", UNSET)

        _gateway_server_id = d.pop("gatewayServerId", UNSET)
        gateway_server_id: UUID | Unset
        if isinstance(_gateway_server_id, Unset):
            gateway_server_id = UNSET
        else:
            gateway_server_id = UUID(_gateway_server_id)

        google_cloud_external_repository_account_model = cls(
            credentials_id=credentials_id,
            backup_appliance_id=backup_appliance_id,
            gateway_server_id=gateway_server_id,
        )

        google_cloud_external_repository_account_model.additional_properties = d
        return google_cloud_external_repository_account_model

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
