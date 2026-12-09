from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_host_role import EStorageHostRole
from ..models.e_suspicious_activity_severity import ESuspiciousActivitySeverity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_host_vi_backup_options_model import (
        StorageHostViBackupOptionsModel,
    )


T = TypeVar("T", bound="StorageHostModel")


@_attrs_define
class StorageHostModel:
    """Storage host added to the backup infrastructure.

    Attributes:
        id (UUID): Storage host ID.
        name (str): Storage host name.
        storage_plugin_id (UUID): ID of the storage plug-in that the storage host uses. The value is the public ID of
            the Universal Storage API plug-in. You cannot change the value after the storage host is added.
        credentials_id (UUID): ID of the credentials record used to connect to the storage system. To get the ID, run
            the [Get All Credentials](Credentials#operation/GetAllCreds) request.
        connection_point (str | Unset): DNS name or IP address used to connect to the storage system. The value may
            differ from `name`, which is the name reported by the storage system. You cannot change the value after the
            storage host is added.
        description (str | Unset): Storage host description.
        port (int | Unset): TCP port used to connect to the storage system.
        roles (list[EStorageHostRole] | Unset): Array of roles enabled on the storage host. If you specify the array in
            the request body, it must contain `ViBackup`.
        parent_id (UUID | Unset): ID of the parent host. The response contains the property only for child hosts.
        vi_backup (StorageHostViBackupOptionsModel | Unset): Settings of the `ViBackup` role (VMware vSphere snapshot
            integration).
        malware_status (ESuspiciousActivitySeverity | Unset): Malware status.
    """

    id: UUID
    name: str
    storage_plugin_id: UUID
    credentials_id: UUID
    connection_point: str | Unset = UNSET
    description: str | Unset = UNSET
    port: int | Unset = UNSET
    roles: list[EStorageHostRole] | Unset = UNSET
    parent_id: UUID | Unset = UNSET
    vi_backup: StorageHostViBackupOptionsModel | Unset = UNSET
    malware_status: ESuspiciousActivitySeverity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        storage_plugin_id = str(self.storage_plugin_id)

        credentials_id = str(self.credentials_id)

        connection_point = self.connection_point

        description = self.description

        port = self.port

        roles: list[str] | Unset = UNSET
        if not isinstance(self.roles, Unset):
            roles = []
            for roles_item_data in self.roles:
                roles_item = roles_item_data.value
                roles.append(roles_item)

        parent_id: str | Unset = UNSET
        if not isinstance(self.parent_id, Unset):
            parent_id = str(self.parent_id)

        vi_backup: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vi_backup, Unset):
            vi_backup = self.vi_backup.to_dict()

        malware_status: str | Unset = UNSET
        if not isinstance(self.malware_status, Unset):
            malware_status = self.malware_status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "storagePluginId": storage_plugin_id,
                "credentialsId": credentials_id,
            }
        )
        if connection_point is not UNSET:
            field_dict["connectionPoint"] = connection_point
        if description is not UNSET:
            field_dict["description"] = description
        if port is not UNSET:
            field_dict["port"] = port
        if roles is not UNSET:
            field_dict["roles"] = roles
        if parent_id is not UNSET:
            field_dict["parentId"] = parent_id
        if vi_backup is not UNSET:
            field_dict["viBackup"] = vi_backup
        if malware_status is not UNSET:
            field_dict["malwareStatus"] = malware_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.storage_host_vi_backup_options_model import (
            StorageHostViBackupOptionsModel,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        storage_plugin_id = UUID(d.pop("storagePluginId"))

        credentials_id = UUID(d.pop("credentialsId"))

        connection_point = d.pop("connectionPoint", UNSET)

        description = d.pop("description", UNSET)

        port = d.pop("port", UNSET)

        _roles = d.pop("roles", UNSET)
        roles: list[EStorageHostRole] | Unset = UNSET
        if _roles is not UNSET:
            roles = []
            for roles_item_data in _roles:
                roles_item = EStorageHostRole(roles_item_data)

                roles.append(roles_item)

        _parent_id = d.pop("parentId", UNSET)
        parent_id: UUID | Unset
        if isinstance(_parent_id, Unset):
            parent_id = UNSET
        else:
            parent_id = UUID(_parent_id)

        _vi_backup = d.pop("viBackup", UNSET)
        vi_backup: StorageHostViBackupOptionsModel | Unset
        if isinstance(_vi_backup, Unset):
            vi_backup = UNSET
        else:
            vi_backup = StorageHostViBackupOptionsModel.from_dict(_vi_backup)

        _malware_status = d.pop("malwareStatus", UNSET)
        malware_status: ESuspiciousActivitySeverity | Unset
        if isinstance(_malware_status, Unset):
            malware_status = UNSET
        else:
            malware_status = ESuspiciousActivitySeverity(_malware_status)

        storage_host_model = cls(
            id=id,
            name=name,
            storage_plugin_id=storage_plugin_id,
            credentials_id=credentials_id,
            connection_point=connection_point,
            description=description,
            port=port,
            roles=roles,
            parent_id=parent_id,
            vi_backup=vi_backup,
            malware_status=malware_status,
        )

        storage_host_model.additional_properties = d
        return storage_host_model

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
