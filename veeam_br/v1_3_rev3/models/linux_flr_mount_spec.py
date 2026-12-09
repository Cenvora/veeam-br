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
    from ..models.linux_flr_mount_server_settings import LinuxFlrMountServerSettings


T = TypeVar("T", bound="LinuxFlrMountSpec")


@_attrs_define
class LinuxFlrMountSpec:
    """Restore settings for Linux file systems.

    Attributes:
        restore_point_id (UUID): ID of the restore point from which you want to restore files. To get the ID, run the
            [Get All Restore Points](Restore-Points#operation/GetAllObjectRestorePoints) request.
        type_ (EFlrType): Restore type.
        auto_unmount (FlrAutoUnmountModel): Settings for automatic unmount of the file system.
        mount_mode (EFlrMountModeType): Mount mode.
        mount_server (LinuxFlrMountServerSettings): Mount server settings for file restore from Linux machines. Specify
            exactly one of `mountServerId`, `helperHost`, `helperAppliance`, or `originalHost` according to the value of
            `mountServerType`.
        reason (str | Unset): Reason for restoring files.
        staging_host (FlrStagingHostSpec | Unset): Settings of the staging ESXi host for file-level restore from a
            storage snapshot restore point. If you omit `resourcePool` and `vmFolder`, Veeam Backup & Replication uses the
            default settings of the host.
    """

    restore_point_id: UUID
    type_: EFlrType
    auto_unmount: FlrAutoUnmountModel
    mount_mode: EFlrMountModeType
    mount_server: LinuxFlrMountServerSettings
    reason: str | Unset = UNSET
    staging_host: FlrStagingHostSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_point_id = str(self.restore_point_id)

        type_ = self.type_.value

        auto_unmount = self.auto_unmount.to_dict()

        mount_mode = self.mount_mode.value

        mount_server = self.mount_server.to_dict()

        reason = self.reason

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
                "mountServer": mount_server,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if staging_host is not UNSET:
            field_dict["stagingHost"] = staging_host

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.flr_auto_unmount_model import FlrAutoUnmountModel
        from ..models.flr_staging_host_spec import FlrStagingHostSpec
        from ..models.linux_flr_mount_server_settings import LinuxFlrMountServerSettings

        d = dict(src_dict)
        restore_point_id = UUID(d.pop("restorePointId"))

        type_ = EFlrType(d.pop("type"))

        auto_unmount = FlrAutoUnmountModel.from_dict(d.pop("autoUnmount"))

        mount_mode = EFlrMountModeType(d.pop("mountMode"))

        mount_server = LinuxFlrMountServerSettings.from_dict(d.pop("mountServer"))

        reason = d.pop("reason", UNSET)

        _staging_host = d.pop("stagingHost", UNSET)
        staging_host: FlrStagingHostSpec | Unset
        if isinstance(_staging_host, Unset):
            staging_host = UNSET
        else:
            staging_host = FlrStagingHostSpec.from_dict(_staging_host)

        linux_flr_mount_spec = cls(
            restore_point_id=restore_point_id,
            type_=type_,
            auto_unmount=auto_unmount,
            mount_mode=mount_mode,
            mount_server=mount_server,
            reason=reason,
            staging_host=staging_host,
        )

        linux_flr_mount_spec.additional_properties = d
        return linux_flr_mount_spec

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
