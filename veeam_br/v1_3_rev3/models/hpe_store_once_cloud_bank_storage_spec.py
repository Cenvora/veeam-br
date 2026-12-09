from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hpe_store_once_repository_settings_model import (
        HPEStoreOnceRepositorySettingsModel,
    )
    from ..models.hpe_store_once_storage_settings_model import (
        HPEStoreOnceStorageSettingsModel,
    )
    from ..models.mount_servers_settings_model import MountServersSettingsModel


T = TypeVar("T", bound="HPEStoreOnceCloudBankStorageSpec")


@_attrs_define
class HPEStoreOnceCloudBankStorageSpec:
    """HPE StoreOnce Cloud Bank deduplication appliance repository.

    Attributes:
        name (str): Name of the backup repository.
        description (str): Description of the backup repository.
        type_ (ERepositoryType): Repository type.
        hpe_store_once (HPEStoreOnceStorageSettingsModel): HPE StoreOnce storage settings.
        repository (HPEStoreOnceRepositorySettingsModel): HPE StoreOnce repository settings.
        unique_id (str | Unset): Unique ID that identifies the backup repository.
        import_backup (bool | Unset): If `true`, Veeam Backup & Replication will search the repository for existing
            backups and import them automatically.
        import_index (bool | Unset): If `true`, Veeam Backup & Replication will import the guest OS file system index.
        mount_servers (MountServersSettingsModel | Unset): Mount server settings.
    """

    name: str
    description: str
    type_: ERepositoryType
    hpe_store_once: HPEStoreOnceStorageSettingsModel
    repository: HPEStoreOnceRepositorySettingsModel
    unique_id: str | Unset = UNSET
    import_backup: bool | Unset = UNSET
    import_index: bool | Unset = UNSET
    mount_servers: MountServersSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        type_ = self.type_.value

        hpe_store_once = self.hpe_store_once.to_dict()

        repository = self.repository.to_dict()

        unique_id = self.unique_id

        import_backup = self.import_backup

        import_index = self.import_index

        mount_servers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mount_servers, Unset):
            mount_servers = self.mount_servers.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
                "type": type_,
                "hpeStoreOnce": hpe_store_once,
                "repository": repository,
            }
        )
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id
        if import_backup is not UNSET:
            field_dict["importBackup"] = import_backup
        if import_index is not UNSET:
            field_dict["importIndex"] = import_index
        if mount_servers is not UNSET:
            field_dict["mountServers"] = mount_servers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.hpe_store_once_repository_settings_model import (
            HPEStoreOnceRepositorySettingsModel,
        )
        from ..models.hpe_store_once_storage_settings_model import (
            HPEStoreOnceStorageSettingsModel,
        )
        from ..models.mount_servers_settings_model import MountServersSettingsModel

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        type_ = ERepositoryType(d.pop("type"))

        hpe_store_once = HPEStoreOnceStorageSettingsModel.from_dict(
            d.pop("hpeStoreOnce")
        )

        repository = HPEStoreOnceRepositorySettingsModel.from_dict(d.pop("repository"))

        unique_id = d.pop("uniqueId", UNSET)

        import_backup = d.pop("importBackup", UNSET)

        import_index = d.pop("importIndex", UNSET)

        _mount_servers = d.pop("mountServers", UNSET)
        mount_servers: MountServersSettingsModel | Unset
        if isinstance(_mount_servers, Unset):
            mount_servers = UNSET
        else:
            mount_servers = MountServersSettingsModel.from_dict(_mount_servers)

        hpe_store_once_cloud_bank_storage_spec = cls(
            name=name,
            description=description,
            type_=type_,
            hpe_store_once=hpe_store_once,
            repository=repository,
            unique_id=unique_id,
            import_backup=import_backup,
            import_index=import_index,
            mount_servers=mount_servers,
        )

        hpe_store_once_cloud_bank_storage_spec.additional_properties = d
        return hpe_store_once_cloud_bank_storage_spec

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
