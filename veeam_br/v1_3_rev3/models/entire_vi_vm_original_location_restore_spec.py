from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_entire_vm_restore_mode_type import EEntireVMRestoreModeType
from ..models.e_storage_policy_action import EStoragePolicyAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.restore_proxy_spec import RestoreProxySpec
    from ..models.secure_restore_spec import SecureRestoreSpec


T = TypeVar("T", bound="EntireViVMOriginalLocationRestoreSpec")


@_attrs_define
class EntireViVMOriginalLocationRestoreSpec:
    """Restore to the original location with initial settings.

    Attributes:
        restore_point_id (UUID): ID of the restore point. To get the ID, run the [Get All Restore Points](Restore-
            Points#operation/GetAllObjectRestorePoints) request.
        type_ (EEntireVMRestoreModeType): Entire VM restore mode.

            | Enum Value | Description |
            |---|---|
            | OriginalLocation | Veeam Backup & Replication will restore the entire VM to the original location. |
            | Customized | Veeam Backup & Replication will restore the entire VM to a new location or to the original
            location with new settings.<br><br>Note: If you do not specify an optional property that defines target settings
            (such as VM name, destination host, resource pool, datastore, folder or network), Veeam Backup & Replication
            will try to use the source settings for that property. |
        restore_proxies (RestoreProxySpec | Unset): Backup proxies for VM data transport.
        secure_restore (SecureRestoreSpec | Unset): Secure restore settings.
        power_up (bool | Unset): If `true`, Veeam Backup & Replication powers on the restored VM on the target host.
        reason (str | Unset): Reason for restoring the VM.
        overwrite (bool | Unset): If `true`, the existing VM with the same name is overwritten.
        quick_rollback (bool | Unset): If `true`, Veeam Backup & Replication performs incremental restore.
        storage_policy_action (EStoragePolicyAction | Unset): Storage policy that Veeam Backup & Replication assigns to
            the restored VM and its disks if the storage policy of the VM was changed or deleted after the backup was
            created. If not specified, the default storage policy of the target datastore is assigned.

            | Enum Value | Description |
            |---|---|
            | Current | Veeam Backup & Replication assigns the storage policy that is currently assigned to the VM. |
            | Stored | Veeam Backup & Replication assigns the storage policy saved in the backup. |
            | Default | Veeam Backup & Replication assigns the default storage policy of the target datastore. |

            If the specified value is not available for the VM (for example, `Current` for a VM that no longer exists, or
            `Stored` for a policy that was deleted), Veeam Backup & Replication assigns the current storage policy if the VM
            exists, and the default storage policy otherwise.
    """

    restore_point_id: UUID
    type_: EEntireVMRestoreModeType
    restore_proxies: RestoreProxySpec | Unset = UNSET
    secure_restore: SecureRestoreSpec | Unset = UNSET
    power_up: bool | Unset = UNSET
    reason: str | Unset = UNSET
    overwrite: bool | Unset = UNSET
    quick_rollback: bool | Unset = UNSET
    storage_policy_action: EStoragePolicyAction | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_point_id = str(self.restore_point_id)

        type_ = self.type_.value

        restore_proxies: dict[str, Any] | Unset = UNSET
        if not isinstance(self.restore_proxies, Unset):
            restore_proxies = self.restore_proxies.to_dict()

        secure_restore: dict[str, Any] | Unset = UNSET
        if not isinstance(self.secure_restore, Unset):
            secure_restore = self.secure_restore.to_dict()

        power_up = self.power_up

        reason = self.reason

        overwrite = self.overwrite

        quick_rollback = self.quick_rollback

        storage_policy_action: str | Unset = UNSET
        if not isinstance(self.storage_policy_action, Unset):
            storage_policy_action = self.storage_policy_action.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restorePointId": restore_point_id,
                "type": type_,
            }
        )
        if restore_proxies is not UNSET:
            field_dict["restoreProxies"] = restore_proxies
        if secure_restore is not UNSET:
            field_dict["secureRestore"] = secure_restore
        if power_up is not UNSET:
            field_dict["powerUp"] = power_up
        if reason is not UNSET:
            field_dict["reason"] = reason
        if overwrite is not UNSET:
            field_dict["overwrite"] = overwrite
        if quick_rollback is not UNSET:
            field_dict["quickRollback"] = quick_rollback
        if storage_policy_action is not UNSET:
            field_dict["storagePolicyAction"] = storage_policy_action

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.restore_proxy_spec import RestoreProxySpec
        from ..models.secure_restore_spec import SecureRestoreSpec

        d = dict(src_dict)
        restore_point_id = UUID(d.pop("restorePointId"))

        type_ = EEntireVMRestoreModeType(d.pop("type"))

        _restore_proxies = d.pop("restoreProxies", UNSET)
        restore_proxies: RestoreProxySpec | Unset
        if isinstance(_restore_proxies, Unset):
            restore_proxies = UNSET
        else:
            restore_proxies = RestoreProxySpec.from_dict(_restore_proxies)

        _secure_restore = d.pop("secureRestore", UNSET)
        secure_restore: SecureRestoreSpec | Unset
        if isinstance(_secure_restore, Unset):
            secure_restore = UNSET
        else:
            secure_restore = SecureRestoreSpec.from_dict(_secure_restore)

        power_up = d.pop("powerUp", UNSET)

        reason = d.pop("reason", UNSET)

        overwrite = d.pop("overwrite", UNSET)

        quick_rollback = d.pop("quickRollback", UNSET)

        _storage_policy_action = d.pop("storagePolicyAction", UNSET)
        storage_policy_action: EStoragePolicyAction | Unset
        if isinstance(_storage_policy_action, Unset):
            storage_policy_action = UNSET
        else:
            storage_policy_action = EStoragePolicyAction(_storage_policy_action)

        entire_vi_vm_original_location_restore_spec = cls(
            restore_point_id=restore_point_id,
            type_=type_,
            restore_proxies=restore_proxies,
            secure_restore=secure_restore,
            power_up=power_up,
            reason=reason,
            overwrite=overwrite,
            quick_rollback=quick_rollback,
            storage_policy_action=storage_policy_action,
        )

        entire_vi_vm_original_location_restore_spec.additional_properties = d
        return entire_vi_vm_original_location_restore_spec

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
