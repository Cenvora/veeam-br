from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_protocol import EStorageProtocol
from ..models.e_storage_volumes_rescan_mode import EStorageVolumesRescanMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.storage_mount_server_model import StorageMountServerModel
    from ..models.storage_volume_filter_entry import StorageVolumeFilterEntry


T = TypeVar("T", bound="StorageHostViBackupOptionsModel")


@_attrs_define
class StorageHostViBackupOptionsModel:
    """Settings of the `ViBackup` role (VMware vSphere snapshot integration).

    Attributes:
        protocols (list[EStorageProtocol] | Unset): Storage protocols enabled for VMware vSphere backup on the storage
            host. Required if you add a storage host. The array must contain at least one protocol.
        mount_servers (list[StorageMountServerModel] | Unset): Mount servers used to access storage snapshots. To use
            the default mount servers, specify an empty array. You can specify at most one Windows mount server and one
            Linux mount server.
        proxy_servers (list[UUID] | Unset): IDs of backup proxies used for VMware vSphere backup. To select backup
            proxies automatically, specify an empty array. To get the IDs, run the [Get All
            Proxies](Proxies#operation/GetAllProxies) request.
        volumes_rescan_mode (EStorageVolumesRescanMode | Unset): Volume rescan mode of the storage host. `Everything` —
            Veeam Backup & Replication rescans all volumes of the host. `IncludedOnly` — Veeam Backup & Replication rescans
            only the volumes in the `includedVolumes` property. `ExceptExcluded` — Veeam Backup & Replication rescans all
            volumes except the volumes in the `excludedVolumes` property.
        included_volumes (list[StorageVolumeFilterEntry] | Unset): Volumes to include if `volumesRescanMode` is
            `IncludedOnly`. The array can contain volume references and wildcard patterns. You cannot specify the array if
            `volumesRescanMode` is `Everything` or `ExceptExcluded`.
        excluded_volumes (list[StorageVolumeFilterEntry] | Unset): Volumes to exclude if `volumesRescanMode` is
            `ExceptExcluded`. The array can contain volume references and wildcard patterns. You cannot specify the array if
            `volumesRescanMode` is `Everything` or `IncludedOnly`.
        create_nfs_export_rules_automatically (bool | Unset): If `true`, Veeam Backup & Replication creates NFS export
            rules automatically when the storage host is saved. The setting applies only if `protocols` contains `Nfs` and
            the storage plug-in supports it, for example, NetApp.
    """

    protocols: list[EStorageProtocol] | Unset = UNSET
    mount_servers: list[StorageMountServerModel] | Unset = UNSET
    proxy_servers: list[UUID] | Unset = UNSET
    volumes_rescan_mode: EStorageVolumesRescanMode | Unset = UNSET
    included_volumes: list[StorageVolumeFilterEntry] | Unset = UNSET
    excluded_volumes: list[StorageVolumeFilterEntry] | Unset = UNSET
    create_nfs_export_rules_automatically: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protocols: list[str] | Unset = UNSET
        if not isinstance(self.protocols, Unset):
            protocols = []
            for protocols_item_data in self.protocols:
                protocols_item = protocols_item_data.value
                protocols.append(protocols_item)

        mount_servers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mount_servers, Unset):
            mount_servers = []
            for mount_servers_item_data in self.mount_servers:
                mount_servers_item = mount_servers_item_data.to_dict()
                mount_servers.append(mount_servers_item)

        proxy_servers: list[str] | Unset = UNSET
        if not isinstance(self.proxy_servers, Unset):
            proxy_servers = []
            for proxy_servers_item_data in self.proxy_servers:
                proxy_servers_item = str(proxy_servers_item_data)
                proxy_servers.append(proxy_servers_item)

        volumes_rescan_mode: str | Unset = UNSET
        if not isinstance(self.volumes_rescan_mode, Unset):
            volumes_rescan_mode = self.volumes_rescan_mode.value

        included_volumes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.included_volumes, Unset):
            included_volumes = []
            for included_volumes_item_data in self.included_volumes:
                included_volumes_item = included_volumes_item_data.to_dict()
                included_volumes.append(included_volumes_item)

        excluded_volumes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.excluded_volumes, Unset):
            excluded_volumes = []
            for excluded_volumes_item_data in self.excluded_volumes:
                excluded_volumes_item = excluded_volumes_item_data.to_dict()
                excluded_volumes.append(excluded_volumes_item)

        create_nfs_export_rules_automatically = (
            self.create_nfs_export_rules_automatically
        )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if protocols is not UNSET:
            field_dict["protocols"] = protocols
        if mount_servers is not UNSET:
            field_dict["mountServers"] = mount_servers
        if proxy_servers is not UNSET:
            field_dict["proxyServers"] = proxy_servers
        if volumes_rescan_mode is not UNSET:
            field_dict["volumesRescanMode"] = volumes_rescan_mode
        if included_volumes is not UNSET:
            field_dict["includedVolumes"] = included_volumes
        if excluded_volumes is not UNSET:
            field_dict["excludedVolumes"] = excluded_volumes
        if create_nfs_export_rules_automatically is not UNSET:
            field_dict["createNfsExportRulesAutomatically"] = (
                create_nfs_export_rules_automatically
            )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.storage_mount_server_model import StorageMountServerModel
        from ..models.storage_volume_filter_entry import StorageVolumeFilterEntry

        d = dict(src_dict)
        _protocols = d.pop("protocols", UNSET)
        protocols: list[EStorageProtocol] | Unset = UNSET
        if _protocols is not UNSET:
            protocols = []
            for protocols_item_data in _protocols:
                protocols_item = EStorageProtocol(protocols_item_data)

                protocols.append(protocols_item)

        _mount_servers = d.pop("mountServers", UNSET)
        mount_servers: list[StorageMountServerModel] | Unset = UNSET
        if _mount_servers is not UNSET:
            mount_servers = []
            for mount_servers_item_data in _mount_servers:
                mount_servers_item = StorageMountServerModel.from_dict(
                    mount_servers_item_data
                )

                mount_servers.append(mount_servers_item)

        _proxy_servers = d.pop("proxyServers", UNSET)
        proxy_servers: list[UUID] | Unset = UNSET
        if _proxy_servers is not UNSET:
            proxy_servers = []
            for proxy_servers_item_data in _proxy_servers:
                proxy_servers_item = UUID(proxy_servers_item_data)

                proxy_servers.append(proxy_servers_item)

        _volumes_rescan_mode = d.pop("volumesRescanMode", UNSET)
        volumes_rescan_mode: EStorageVolumesRescanMode | Unset
        if isinstance(_volumes_rescan_mode, Unset):
            volumes_rescan_mode = UNSET
        else:
            volumes_rescan_mode = EStorageVolumesRescanMode(_volumes_rescan_mode)

        _included_volumes = d.pop("includedVolumes", UNSET)
        included_volumes: list[StorageVolumeFilterEntry] | Unset = UNSET
        if _included_volumes is not UNSET:
            included_volumes = []
            for included_volumes_item_data in _included_volumes:
                included_volumes_item = StorageVolumeFilterEntry.from_dict(
                    included_volumes_item_data
                )

                included_volumes.append(included_volumes_item)

        _excluded_volumes = d.pop("excludedVolumes", UNSET)
        excluded_volumes: list[StorageVolumeFilterEntry] | Unset = UNSET
        if _excluded_volumes is not UNSET:
            excluded_volumes = []
            for excluded_volumes_item_data in _excluded_volumes:
                excluded_volumes_item = StorageVolumeFilterEntry.from_dict(
                    excluded_volumes_item_data
                )

                excluded_volumes.append(excluded_volumes_item)

        create_nfs_export_rules_automatically = d.pop(
            "createNfsExportRulesAutomatically", UNSET
        )

        storage_host_vi_backup_options_model = cls(
            protocols=protocols,
            mount_servers=mount_servers,
            proxy_servers=proxy_servers,
            volumes_rescan_mode=volumes_rescan_mode,
            included_volumes=included_volumes,
            excluded_volumes=excluded_volumes,
            create_nfs_export_rules_automatically=create_nfs_export_rules_automatically,
        )

        storage_host_vi_backup_options_model.additional_properties = d
        return storage_host_vi_backup_options_model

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
