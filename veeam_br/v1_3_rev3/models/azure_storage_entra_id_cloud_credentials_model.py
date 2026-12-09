from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_azure_region_type import EAzureRegionType
from ..models.e_azure_storage_entra_id_authentication_type import (
    EAzureStorageEntraIdAuthenticationType,
)
from ..models.e_azure_storage_entra_id_credentials_creation_mode import (
    EAzureStorageEntraIdCredentialsCreationMode,
)
from ..models.e_cloud_credentials_type import ECloudCredentialsType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureStorageEntraIdCloudCredentialsModel")


@_attrs_define
class AzureStorageEntraIdCloudCredentialsModel:
    """Microsoft Azure storage account (Entra ID) credentials.

    Attributes:
        id (UUID): ID of the cloud credentials record.
        type_ (ECloudCredentialsType): Cloud credentials type.
        account (str): Name of the Microsoft Azure storage account.
        region (EAzureRegionType): Microsoft Azure region.
        tenant_id (str): ID of a tenant (directory) where the Microsoft Entra ID application is registered.
        application_id (str): Client ID assigned to the Microsoft Entra ID application.
        authentication_type (EAzureStorageEntraIdAuthenticationType): Authentication type of the Microsoft Entra ID
            application.

            | Enum Value | Description |
            |---|---|
            | Secret | Password-based authentication with a client secret. |
            | Certificate | Certificate-based authentication. |
        description (str | Unset): Description of the cloud credentials record.
        last_modified (datetime.datetime | Unset): Date and time when the cloud credentials record was last modified.
        unique_id (UUID | Unset): Unique ID that identifies the cloud credentials record.
        creation_mode (EAzureStorageEntraIdCredentialsCreationMode | Unset): Connection method that defines whether you
            want to connect to Microsoft Entra ID using an existing or a newly created app registration.
    """

    id: UUID
    type_: ECloudCredentialsType
    account: str
    region: EAzureRegionType
    tenant_id: str
    application_id: str
    authentication_type: EAzureStorageEntraIdAuthenticationType
    description: str | Unset = UNSET
    last_modified: datetime.datetime | Unset = UNSET
    unique_id: UUID | Unset = UNSET
    creation_mode: EAzureStorageEntraIdCredentialsCreationMode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        type_ = self.type_.value

        account = self.account

        region = self.region.value

        tenant_id = self.tenant_id

        application_id = self.application_id

        authentication_type = self.authentication_type.value

        description = self.description

        last_modified: str | Unset = UNSET
        if not isinstance(self.last_modified, Unset):
            last_modified = self.last_modified.isoformat()

        unique_id: str | Unset = UNSET
        if not isinstance(self.unique_id, Unset):
            unique_id = str(self.unique_id)

        creation_mode: str | Unset = UNSET
        if not isinstance(self.creation_mode, Unset):
            creation_mode = self.creation_mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "account": account,
                "region": region,
                "tenantId": tenant_id,
                "applicationId": application_id,
                "authenticationType": authentication_type,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if last_modified is not UNSET:
            field_dict["lastModified"] = last_modified
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id
        if creation_mode is not UNSET:
            field_dict["creationMode"] = creation_mode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        type_ = ECloudCredentialsType(d.pop("type"))

        account = d.pop("account")

        region = EAzureRegionType(d.pop("region"))

        tenant_id = d.pop("tenantId")

        application_id = d.pop("applicationId")

        authentication_type = EAzureStorageEntraIdAuthenticationType(
            d.pop("authenticationType")
        )

        description = d.pop("description", UNSET)

        _last_modified = d.pop("lastModified", UNSET)
        last_modified: datetime.datetime | Unset
        if isinstance(_last_modified, Unset):
            last_modified = UNSET
        else:
            last_modified = datetime.datetime.fromisoformat(_last_modified)

        _unique_id = d.pop("uniqueId", UNSET)
        unique_id: UUID | Unset
        if isinstance(_unique_id, Unset):
            unique_id = UNSET
        else:
            unique_id = UUID(_unique_id)

        _creation_mode = d.pop("creationMode", UNSET)
        creation_mode: EAzureStorageEntraIdCredentialsCreationMode | Unset
        if isinstance(_creation_mode, Unset):
            creation_mode = UNSET
        else:
            creation_mode = EAzureStorageEntraIdCredentialsCreationMode(_creation_mode)

        azure_storage_entra_id_cloud_credentials_model = cls(
            id=id,
            type_=type_,
            account=account,
            region=region,
            tenant_id=tenant_id,
            application_id=application_id,
            authentication_type=authentication_type,
            description=description,
            last_modified=last_modified,
            unique_id=unique_id,
            creation_mode=creation_mode,
        )

        azure_storage_entra_id_cloud_credentials_model.additional_properties = d
        return azure_storage_entra_id_cloud_credentials_model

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
