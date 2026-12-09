from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_azure_region_type import EAzureRegionType
from ..models.e_azure_storage_entra_id_credentials_creation_mode import (
    EAzureStorageEntraIdCredentialsCreationMode,
)
from ..models.e_cloud_credentials_type import ECloudCredentialsType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.azure_storage_entra_id_credentials_existing_account_spec import (
        AzureStorageEntraIdCredentialsExistingAccountSpec,
    )
    from ..models.azure_storage_entra_id_credentials_new_account_spec import (
        AzureStorageEntraIdCredentialsNewAccountSpec,
    )


T = TypeVar("T", bound="AzureStorageEntraIdCloudCredentialsSpec")


@_attrs_define
class AzureStorageEntraIdCloudCredentialsSpec:
    """Settings for Microsoft Azure storage account (Entra ID) credentials.

    Attributes:
        type_ (ECloudCredentialsType): Cloud credentials type.
        account (str): Name of the Microsoft Azure storage account.
        region (EAzureRegionType): Microsoft Azure region.
        creation_mode (EAzureStorageEntraIdCredentialsCreationMode): Connection method that defines whether you want to
            connect to Microsoft Entra ID using an existing or a newly created app registration.
        description (str | Unset): Description of the cloud credentials record.
        unique_id (UUID | Unset): Unique ID that identifies the cloud credentials record.
        new_account (AzureStorageEntraIdCredentialsNewAccountSpec | Unset): New Microsoft Entra ID app registration.
        existing_account (AzureStorageEntraIdCredentialsExistingAccountSpec | Unset): Existing Microsoft Entra ID
            application. For password-based authentication, specify the client secret. For certificate-based authentication,
            specify the certificate and password.
    """

    type_: ECloudCredentialsType
    account: str
    region: EAzureRegionType
    creation_mode: EAzureStorageEntraIdCredentialsCreationMode
    description: str | Unset = UNSET
    unique_id: UUID | Unset = UNSET
    new_account: AzureStorageEntraIdCredentialsNewAccountSpec | Unset = UNSET
    existing_account: AzureStorageEntraIdCredentialsExistingAccountSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        account = self.account

        region = self.region.value

        creation_mode = self.creation_mode.value

        description = self.description

        unique_id: str | Unset = UNSET
        if not isinstance(self.unique_id, Unset):
            unique_id = str(self.unique_id)

        new_account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.new_account, Unset):
            new_account = self.new_account.to_dict()

        existing_account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.existing_account, Unset):
            existing_account = self.existing_account.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "account": account,
                "region": region,
                "creationMode": creation_mode,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id
        if new_account is not UNSET:
            field_dict["newAccount"] = new_account
        if existing_account is not UNSET:
            field_dict["existingAccount"] = existing_account

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.azure_storage_entra_id_credentials_existing_account_spec import (
            AzureStorageEntraIdCredentialsExistingAccountSpec,
        )
        from ..models.azure_storage_entra_id_credentials_new_account_spec import (
            AzureStorageEntraIdCredentialsNewAccountSpec,
        )

        d = dict(src_dict)
        type_ = ECloudCredentialsType(d.pop("type"))

        account = d.pop("account")

        region = EAzureRegionType(d.pop("region"))

        creation_mode = EAzureStorageEntraIdCredentialsCreationMode(
            d.pop("creationMode")
        )

        description = d.pop("description", UNSET)

        _unique_id = d.pop("uniqueId", UNSET)
        unique_id: UUID | Unset
        if isinstance(_unique_id, Unset):
            unique_id = UNSET
        else:
            unique_id = UUID(_unique_id)

        _new_account = d.pop("newAccount", UNSET)
        new_account: AzureStorageEntraIdCredentialsNewAccountSpec | Unset
        if isinstance(_new_account, Unset):
            new_account = UNSET
        else:
            new_account = AzureStorageEntraIdCredentialsNewAccountSpec.from_dict(
                _new_account
            )

        _existing_account = d.pop("existingAccount", UNSET)
        existing_account: AzureStorageEntraIdCredentialsExistingAccountSpec | Unset
        if isinstance(_existing_account, Unset):
            existing_account = UNSET
        else:
            existing_account = (
                AzureStorageEntraIdCredentialsExistingAccountSpec.from_dict(
                    _existing_account
                )
            )

        azure_storage_entra_id_cloud_credentials_spec = cls(
            type_=type_,
            account=account,
            region=region,
            creation_mode=creation_mode,
            description=description,
            unique_id=unique_id,
            new_account=new_account,
            existing_account=existing_account,
        )

        azure_storage_entra_id_cloud_credentials_spec.additional_properties = d
        return azure_storage_entra_id_cloud_credentials_spec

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
