from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_object_model import (
        ApplicationBackupPolicyObjectModel,
    )


T = TypeVar("T", bound="MsSqlProcessingOptionsModel")


@_attrs_define
class MsSqlProcessingOptionsModel:
    """Microsoft SQL Server transaction log processing options for individual objects. The object must be within the policy
    scope, but you do not need to add it to `databases.includes`. Veeam Backup & Replication identifies the object by
    `object.id` within the policy scope and ignores `object.type` and `object.parentContainerId`. All properties except
    `object` are optional. If you omit a property, Veeam Backup & Replication uses its default value.

        Attributes:
            object_ (ApplicationBackupPolicyObjectModel): Inventory object of an application backup policy: an object of the
                backup scope, or an object that has its own credentials or processing options. In requests, Veeam Backup &
                Replication identifies the object by `id` and ignores `type`. The response always contains `type`.
            log_backup_enabled (bool | Unset): If `true`, transaction logs of the object are backed up every
                `logBackupPeriodMinutes` minutes. If omitted, the default value is used.
            log_backup_period_minutes (int | Unset): Frequency of transaction log backups, in minutes. The value applies
                only if `logBackupEnabled` is `true`. If you omit the property, Veeam Backup & Replication uses the default
                value.
            copy_only_log_backup_enabled (bool | Unset): If `true`, transaction log backups are created in copy-only mode.
                If omitted, the default value is used.
    """

    object_: ApplicationBackupPolicyObjectModel
    log_backup_enabled: bool | Unset = UNSET
    log_backup_period_minutes: int | Unset = UNSET
    copy_only_log_backup_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.to_dict()

        log_backup_enabled = self.log_backup_enabled

        log_backup_period_minutes = self.log_backup_period_minutes

        copy_only_log_backup_enabled = self.copy_only_log_backup_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
            }
        )
        if log_backup_enabled is not UNSET:
            field_dict["logBackupEnabled"] = log_backup_enabled
        if log_backup_period_minutes is not UNSET:
            field_dict["logBackupPeriodMinutes"] = log_backup_period_minutes
        if copy_only_log_backup_enabled is not UNSET:
            field_dict["copyOnlyLogBackupEnabled"] = copy_only_log_backup_enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_object_model import (
            ApplicationBackupPolicyObjectModel,
        )

        d = dict(src_dict)
        object_ = ApplicationBackupPolicyObjectModel.from_dict(d.pop("object"))

        log_backup_enabled = d.pop("logBackupEnabled", UNSET)

        log_backup_period_minutes = d.pop("logBackupPeriodMinutes", UNSET)

        copy_only_log_backup_enabled = d.pop("copyOnlyLogBackupEnabled", UNSET)

        ms_sql_processing_options_model = cls(
            object_=object_,
            log_backup_enabled=log_backup_enabled,
            log_backup_period_minutes=log_backup_period_minutes,
            copy_only_log_backup_enabled=copy_only_log_backup_enabled,
        )

        ms_sql_processing_options_model.additional_properties = d
        return ms_sql_processing_options_model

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
