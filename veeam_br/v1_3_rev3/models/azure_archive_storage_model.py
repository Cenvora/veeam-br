from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.azure_archive_storage_account_model import (
        AzureArchiveStorageAccountModel,
    )
    from ..models.azure_archive_storage_container_model import (
        AzureArchiveStorageContainerModel,
    )
    from ..models.azure_storage_proxy_model import AzureStorageProxyModel


T = TypeVar("T", bound="AzureArchiveStorageModel")


@_attrs_define
class AzureArchiveStorageModel:
    """Microsoft Azure Archive storage.

    Attributes:
        id (UUID): Backup repository ID.
        name (str): Name of the backup repository.
        description (str): Description of the backup repository.
        type_ (ERepositoryType): Repository type.
        account (AzureArchiveStorageAccountModel): Account used to access the Microsoft Azure Archive storage.
        container (AzureArchiveStorageContainerModel): Microsoft Azure Archive container where backup data is stored.
        unique_id (str | Unset): Unique ID that identifies the backup repository.
        proxy_appliance (AzureStorageProxyModel | Unset): Microsoft Azure storage proxy appliance.
    """

    id: UUID
    name: str
    description: str
    type_: ERepositoryType
    account: AzureArchiveStorageAccountModel
    container: AzureArchiveStorageContainerModel
    unique_id: str | Unset = UNSET
    proxy_appliance: AzureStorageProxyModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        description = self.description

        type_ = self.type_.value

        account = self.account.to_dict()

        container = self.container.to_dict()

        unique_id = self.unique_id

        proxy_appliance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.proxy_appliance, Unset):
            proxy_appliance = self.proxy_appliance.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "type": type_,
                "account": account,
                "container": container,
            }
        )
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id
        if proxy_appliance is not UNSET:
            field_dict["proxyAppliance"] = proxy_appliance

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.azure_archive_storage_account_model import (
            AzureArchiveStorageAccountModel,
        )
        from ..models.azure_archive_storage_container_model import (
            AzureArchiveStorageContainerModel,
        )
        from ..models.azure_storage_proxy_model import AzureStorageProxyModel

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        description = d.pop("description")

        type_ = ERepositoryType(d.pop("type"))

        account = AzureArchiveStorageAccountModel.from_dict(d.pop("account"))

        container = AzureArchiveStorageContainerModel.from_dict(d.pop("container"))

        unique_id = d.pop("uniqueId", UNSET)

        _proxy_appliance = d.pop("proxyAppliance", UNSET)
        proxy_appliance: AzureStorageProxyModel | Unset
        if isinstance(_proxy_appliance, Unset):
            proxy_appliance = UNSET
        else:
            proxy_appliance = AzureStorageProxyModel.from_dict(_proxy_appliance)

        azure_archive_storage_model = cls(
            id=id,
            name=name,
            description=description,
            type_=type_,
            account=account,
            container=container,
            unique_id=unique_id,
            proxy_appliance=proxy_appliance,
        )

        azure_archive_storage_model.additional_properties = d
        return azure_archive_storage_model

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
