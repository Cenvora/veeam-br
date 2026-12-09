from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_host_role import EStorageHostRole
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_host_vi_backup_options_model import (
        StorageHostViBackupOptionsModel,
    )


T = TypeVar("T", bound="StorageHostSpec")


@_attrs_define
class StorageHostSpec:
    """Storage host settings.

    Attributes:
        storage_plugin_id (UUID): ID of the storage plug-in that the storage host uses. To get the ID, run the [Get All
            Storage Plug-ins](Storage-Plugins#operation/GetAllStoragePlugins) request.
        connection_point (str): DNS name or IP address used to connect to the storage system.
        credentials_id (UUID): ID of the credentials record used to connect to the storage system. To get the ID, run
            the [Get All Credentials](Credentials#operation/GetAllCreds) request.
        roles (list[EStorageHostRole]): Array of roles to enable on the storage host. The array must contain `ViBackup`,
            and the `viBackup` property is required. Other roles without `ViBackup` are not supported.
        description (str | Unset): Storage host description.
        port (int | Unset): TCP port used to connect to the storage system. If you do not specify the port, Veeam Backup
            & Replication uses the default port of the storage plug-in.
        vi_backup (StorageHostViBackupOptionsModel | Unset): Settings of the `ViBackup` role (VMware vSphere snapshot
            integration).
    """

    storage_plugin_id: UUID
    connection_point: str
    credentials_id: UUID
    roles: list[EStorageHostRole]
    description: str | Unset = UNSET
    port: int | Unset = UNSET
    vi_backup: StorageHostViBackupOptionsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        storage_plugin_id = str(self.storage_plugin_id)

        connection_point = self.connection_point

        credentials_id = str(self.credentials_id)

        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.value
            roles.append(roles_item)

        description = self.description

        port = self.port

        vi_backup: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vi_backup, Unset):
            vi_backup = self.vi_backup.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "storagePluginId": storage_plugin_id,
                "connectionPoint": connection_point,
                "credentialsId": credentials_id,
                "roles": roles,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if port is not UNSET:
            field_dict["port"] = port
        if vi_backup is not UNSET:
            field_dict["viBackup"] = vi_backup

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.storage_host_vi_backup_options_model import (
            StorageHostViBackupOptionsModel,
        )

        d = dict(src_dict)
        storage_plugin_id = UUID(d.pop("storagePluginId"))

        connection_point = d.pop("connectionPoint")

        credentials_id = UUID(d.pop("credentialsId"))

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = EStorageHostRole(roles_item_data)

            roles.append(roles_item)

        description = d.pop("description", UNSET)

        port = d.pop("port", UNSET)

        _vi_backup = d.pop("viBackup", UNSET)
        vi_backup: StorageHostViBackupOptionsModel | Unset
        if isinstance(_vi_backup, Unset):
            vi_backup = UNSET
        else:
            vi_backup = StorageHostViBackupOptionsModel.from_dict(_vi_backup)

        storage_host_spec = cls(
            storage_plugin_id=storage_plugin_id,
            connection_point=connection_point,
            credentials_id=credentials_id,
            roles=roles,
            description=description,
            port=port,
            vi_backup=vi_backup,
        )

        storage_host_spec.additional_properties = d
        return storage_host_spec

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
