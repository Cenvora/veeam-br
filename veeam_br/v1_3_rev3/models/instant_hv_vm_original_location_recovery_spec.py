from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_instant_vm_recovery_mode_type import EInstantVMRecoveryModeType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.secure_restore_spec import SecureRestoreSpec


T = TypeVar("T", bound="InstantHvVMOriginalLocationRecoverySpec")


@_attrs_define
class InstantHvVMOriginalLocationRecoverySpec:
    """Instant Recovery to the original location with initial settings.

    Attributes:
        restore_point_id (UUID): ID of the restore point. To get the ID, run the [Get All Restore Points](Restore-
            Points#operation/GetAllObjectRestorePoints) request.
        type_ (EInstantVMRecoveryModeType): Instant Recovery restore mode.

            | Enum Value | Description |
            |---|---|
            | OriginalLocation | Veeam Backup & Replication will perform Instant Recovery to the original location. |
            | Customized | Veeam Backup & Replication will perform Instant Recovery to a new location or to the original
            location with new settings.<br><br>Note: If you do not specify an optional property that defines target settings
            (such as VM name, destination host, resource pool, folder and so on), Veeam Backup & Replication will try to use
            the source settings for that property. |
            | OtherPlatform | Veeam Backup & Replication will perform Instant Recovery of a machine from a backup created on
            another platform to a new location. |
        secure_restore (SecureRestoreSpec | Unset): Secure restore settings.
        power_up (bool | Unset): If `true`, Veeam Backup & Replication powers on the restored VM on the target host.
        reason (str | Unset): Reason for restoring the VM.
        share_credentials_id (UUID | Unset): ID of the credentials record used to access the network share where the
            backup files of the restore point are stored. Specify the property if the share requires authentication. To get
            the ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
    """

    restore_point_id: UUID
    type_: EInstantVMRecoveryModeType
    secure_restore: SecureRestoreSpec | Unset = UNSET
    power_up: bool | Unset = UNSET
    reason: str | Unset = UNSET
    share_credentials_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_point_id = str(self.restore_point_id)

        type_ = self.type_.value

        secure_restore: dict[str, Any] | Unset = UNSET
        if not isinstance(self.secure_restore, Unset):
            secure_restore = self.secure_restore.to_dict()

        power_up = self.power_up

        reason = self.reason

        share_credentials_id: str | Unset = UNSET
        if not isinstance(self.share_credentials_id, Unset):
            share_credentials_id = str(self.share_credentials_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restorePointId": restore_point_id,
                "type": type_,
            }
        )
        if secure_restore is not UNSET:
            field_dict["secureRestore"] = secure_restore
        if power_up is not UNSET:
            field_dict["powerUp"] = power_up
        if reason is not UNSET:
            field_dict["reason"] = reason
        if share_credentials_id is not UNSET:
            field_dict["shareCredentialsId"] = share_credentials_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.secure_restore_spec import SecureRestoreSpec

        d = dict(src_dict)
        restore_point_id = UUID(d.pop("restorePointId"))

        type_ = EInstantVMRecoveryModeType(d.pop("type"))

        _secure_restore = d.pop("secureRestore", UNSET)
        secure_restore: SecureRestoreSpec | Unset
        if isinstance(_secure_restore, Unset):
            secure_restore = UNSET
        else:
            secure_restore = SecureRestoreSpec.from_dict(_secure_restore)

        power_up = d.pop("powerUp", UNSET)

        reason = d.pop("reason", UNSET)

        _share_credentials_id = d.pop("shareCredentialsId", UNSET)
        share_credentials_id: UUID | Unset
        if isinstance(_share_credentials_id, Unset):
            share_credentials_id = UNSET
        else:
            share_credentials_id = UUID(_share_credentials_id)

        instant_hv_vm_original_location_recovery_spec = cls(
            restore_point_id=restore_point_id,
            type_=type_,
            secure_restore=secure_restore,
            power_up=power_up,
            reason=reason,
            share_credentials_id=share_credentials_id,
        )

        instant_hv_vm_original_location_recovery_spec.additional_properties = d
        return instant_hv_vm_original_location_recovery_spec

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
