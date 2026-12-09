from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_publish_backup_content_mode_type import EPublishBackupContentModeType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.credentials_spec import CredentialsSpec


T = TypeVar("T", bound="ManagedServerTargetPublishSpec")


@_attrs_define
class ManagedServerTargetPublishSpec:
    """Settings for publishing disks to an existing managed server. Veeam Backup & Replication detects the operating system
    and the data transfer method from the settings of the managed server. By default, Veeam Backup & Replication
    connects to the managed server with the credentials specified for the server. To use other credentials, specify
    either a credentials record (`credentialsId`) or single-use credentials (`singleUseCredentials`), but not both.

        Attributes:
            restore_point_id (UUID): Restore point ID. You can use restore points from backups and snapshot replicas. To get
                the ID, run the [Get All Restore Points](Restore-Points#operation/GetAllObjectRestorePoints) or [Get All Replica
                Restore Points](Replica-Restore-Points#operation/GetAllObjectReplicaRestorePoints) request.
            type_ (EPublishBackupContentModeType): Disk publishing target and mode.

                | Enum Value | Description |
                |---|---|
                | ISCSITarget | Automatic iSCSI mode. Use this mode if you want Veeam Backup & Replication to automatically
                configure the iSCSI initiator, start an iSCSI session and allow the specified target Microsoft Windows server to
                access disk content. |
                | ISCSIWindowsMount | Manual iSCSI mode. Use this mode if you want to manually start an iSCSI session from any
                Microsoft Windows server that has access to the iSCSI target server (mount server). |
                | FUSELinuxMount | FUSE mode. Use this mode to allow the specified target Linux or Unix server to access disk
                content. |
                | ManagedServer | Attach to an existing managed server identified by its ID. Operating system, credentials and
                transport are resolved on the server side. |
                | OriginalHost | Attach back to the original host the backup was taken from. Endpoint, credentials and transport
                are resolved on the server side. Available only for agent and physical backups. |
            host_id (UUID): ID of the managed server to which Veeam Backup & Replication attaches the published disks. To
                get the ID, run the [Get All Servers](Managed-Servers#operation/GetAllManagedServers) request.
            disk_names (list[str] | Unset): Array of disk names.
            reason (str | Unset): Reason for publishing the backup.
            mount_host_id (UUID | Unset): Mount server ID. To get the ID, run the [Get Mount Servers](Mount-
                Servers#operation/GetAllMountServers) request.
            credentials_id (UUID | Unset): ID of the credentials record used to connect to the managed server. If you
                specify this property, Veeam Backup & Replication uses these credentials instead of the credentials specified
                for the managed server. Do not specify this property together with `singleUseCredentials`. To get the ID, run
                the [Get All Credentials](Credentials#operation/GetAllCreds) request.
            single_use_credentials (CredentialsSpec | Unset): Credentials settings.
    """

    restore_point_id: UUID
    type_: EPublishBackupContentModeType
    host_id: UUID
    disk_names: list[str] | Unset = UNSET
    reason: str | Unset = UNSET
    mount_host_id: UUID | Unset = UNSET
    credentials_id: UUID | Unset = UNSET
    single_use_credentials: CredentialsSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_point_id = str(self.restore_point_id)

        type_ = self.type_.value

        host_id = str(self.host_id)

        disk_names: list[str] | Unset = UNSET
        if not isinstance(self.disk_names, Unset):
            disk_names = self.disk_names

        reason = self.reason

        mount_host_id: str | Unset = UNSET
        if not isinstance(self.mount_host_id, Unset):
            mount_host_id = str(self.mount_host_id)

        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        single_use_credentials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.single_use_credentials, Unset):
            single_use_credentials = self.single_use_credentials.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restorePointId": restore_point_id,
                "type": type_,
                "hostId": host_id,
            }
        )
        if disk_names is not UNSET:
            field_dict["diskNames"] = disk_names
        if reason is not UNSET:
            field_dict["reason"] = reason
        if mount_host_id is not UNSET:
            field_dict["mountHostId"] = mount_host_id
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id
        if single_use_credentials is not UNSET:
            field_dict["singleUseCredentials"] = single_use_credentials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.credentials_spec import CredentialsSpec

        d = dict(src_dict)
        restore_point_id = UUID(d.pop("restorePointId"))

        type_ = EPublishBackupContentModeType(d.pop("type"))

        host_id = UUID(d.pop("hostId"))

        disk_names = cast(list[str], d.pop("diskNames", UNSET))

        reason = d.pop("reason", UNSET)

        _mount_host_id = d.pop("mountHostId", UNSET)
        mount_host_id: UUID | Unset
        if isinstance(_mount_host_id, Unset):
            mount_host_id = UNSET
        else:
            mount_host_id = UUID(_mount_host_id)

        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        _single_use_credentials = d.pop("singleUseCredentials", UNSET)
        single_use_credentials: CredentialsSpec | Unset
        if isinstance(_single_use_credentials, Unset):
            single_use_credentials = UNSET
        else:
            single_use_credentials = CredentialsSpec.from_dict(_single_use_credentials)

        managed_server_target_publish_spec = cls(
            restore_point_id=restore_point_id,
            type_=type_,
            host_id=host_id,
            disk_names=disk_names,
            reason=reason,
            mount_host_id=mount_host_id,
            credentials_id=credentials_id,
            single_use_credentials=single_use_credentials,
        )

        managed_server_target_publish_spec.additional_properties = d
        return managed_server_target_publish_spec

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
