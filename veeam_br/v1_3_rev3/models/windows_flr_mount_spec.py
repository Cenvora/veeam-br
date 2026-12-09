from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_flr_mount_mode_type import EFlrMountModeType
from ..models.e_flr_type import EFlrType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.flr_auto_unmount_model import FlrAutoUnmountModel
    from ..models.flr_staging_host_spec import FlrStagingHostSpec
    from ..models.windows_flr_mount_server_settings import WindowsFlrMountServerSettings


T = TypeVar("T", bound="WindowsFlrMountSpec")


@_attrs_define
class WindowsFlrMountSpec:
    """Settings for restore from Microsoft Windows file systems.

    Attributes:
        restore_point_id (UUID): ID of the restore point from which you want to restore files. To get the ID, run the
            [Get All Restore Points](Restore-Points#operation/GetAllObjectRestorePoints) request.
        type_ (EFlrType): Restore type.
        auto_unmount (FlrAutoUnmountModel): Settings for automatic unmount of the file system.
        mount_mode (EFlrMountModeType): Mount mode.
        reason (str | Unset): Reason for restoring files.
        credentials_id (UUID | Unset): ID of the credentials record used to connect to the source machine. The
            credentials will be used to compare files of the backup and the source machine. To get the ID, run the [Get All
            Credentials](Credentials#operation/GetAllCreds) request.
        mount_server (WindowsFlrMountServerSettings | Unset): Mount server settings for file restore from Microsoft
            Windows machines. Specify these mount server settings if the `mountMode` property is set to `Manual`.
        staging_host (FlrStagingHostSpec | Unset): Settings of the staging ESXi host for file-level restore from a
            storage snapshot restore point. If you omit `resourcePool` and `vmFolder`, Veeam Backup & Replication uses the
            default settings of the host.
    """

    restore_point_id: UUID
    type_: EFlrType
    auto_unmount: FlrAutoUnmountModel
    mount_mode: EFlrMountModeType
    reason: str | Unset = UNSET
    credentials_id: UUID | Unset = UNSET
    mount_server: WindowsFlrMountServerSettings | Unset = UNSET
    staging_host: FlrStagingHostSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_point_id = str(self.restore_point_id)

        type_ = self.type_.value

        auto_unmount = self.auto_unmount.to_dict()

        mount_mode = self.mount_mode.value

        reason = self.reason

        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        mount_server: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mount_server, Unset):
            mount_server = self.mount_server.to_dict()

        staging_host: dict[str, Any] | Unset = UNSET
        if not isinstance(self.staging_host, Unset):
            staging_host = self.staging_host.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restorePointId": restore_point_id,
                "type": type_,
                "autoUnmount": auto_unmount,
                "mountMode": mount_mode,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id
        if mount_server is not UNSET:
            field_dict["mountServer"] = mount_server
        if staging_host is not UNSET:
            field_dict["stagingHost"] = staging_host

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.flr_auto_unmount_model import FlrAutoUnmountModel
        from ..models.flr_staging_host_spec import FlrStagingHostSpec
        from ..models.windows_flr_mount_server_settings import (
            WindowsFlrMountServerSettings,
        )

        d = dict(src_dict)
        restore_point_id = UUID(d.pop("restorePointId"))

        type_ = EFlrType(d.pop("type"))

        auto_unmount = FlrAutoUnmountModel.from_dict(d.pop("autoUnmount"))

        mount_mode = EFlrMountModeType(d.pop("mountMode"))

        reason = d.pop("reason", UNSET)

        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        _mount_server = d.pop("mountServer", UNSET)
        mount_server: WindowsFlrMountServerSettings | Unset
        if isinstance(_mount_server, Unset):
            mount_server = UNSET
        else:
            mount_server = WindowsFlrMountServerSettings.from_dict(_mount_server)

        _staging_host = d.pop("stagingHost", UNSET)
        staging_host: FlrStagingHostSpec | Unset
        if isinstance(_staging_host, Unset):
            staging_host = UNSET
        else:
            staging_host = FlrStagingHostSpec.from_dict(_staging_host)

        windows_flr_mount_spec = cls(
            restore_point_id=restore_point_id,
            type_=type_,
            auto_unmount=auto_unmount,
            mount_mode=mount_mode,
            reason=reason,
            credentials_id=credentials_id,
            mount_server=mount_server,
            staging_host=staging_host,
        )

        windows_flr_mount_spec.additional_properties = d
        return windows_flr_mount_spec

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
