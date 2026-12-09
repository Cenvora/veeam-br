from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_sap_hana_log_backup_mode import ESapHanaLogBackupMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_object_model import (
        ApplicationBackupPolicyObjectModel,
    )


T = TypeVar("T", bound="SapHanaProcessingOptionsModel")


@_attrs_define
class SapHanaProcessingOptionsModel:
    """SAP HANA redo log processing options for individual objects. The object must be within the policy scope, but you do
    not need to add it to `databases.includes`. Veeam Backup & Replication identifies the object by `object.id` within
    the policy scope and ignores `object.type` and `object.parentContainerId`.

        Attributes:
            object_ (ApplicationBackupPolicyObjectModel): Inventory object of an application backup policy: an object of the
                backup scope, or an object that has its own credentials or processing options. In requests, Veeam Backup &
                Replication identifies the object by `id` and ignores `type`. The response always contains `type`.
            log_backup_mode (ESapHanaLogBackupMode): Management mode of SAP HANA redo log backups.

                | Enum Value | Description |
                |---|---|
                | VeeamManaged | Veeam Backup & Replication manages redo log backups. |
                | SapHanaManaged | SAP HANA manages redo log backups. |
            redo_logs_backup_period_minutes (int | Unset): Frequency of redo log backups, in minutes.
    """

    object_: ApplicationBackupPolicyObjectModel
    log_backup_mode: ESapHanaLogBackupMode
    redo_logs_backup_period_minutes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.to_dict()

        log_backup_mode = self.log_backup_mode.value

        redo_logs_backup_period_minutes = self.redo_logs_backup_period_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "logBackupMode": log_backup_mode,
            }
        )
        if redo_logs_backup_period_minutes is not UNSET:
            field_dict["redoLogsBackupPeriodMinutes"] = redo_logs_backup_period_minutes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_object_model import (
            ApplicationBackupPolicyObjectModel,
        )

        d = dict(src_dict)
        object_ = ApplicationBackupPolicyObjectModel.from_dict(d.pop("object"))

        log_backup_mode = ESapHanaLogBackupMode(d.pop("logBackupMode"))

        redo_logs_backup_period_minutes = d.pop("redoLogsBackupPeriodMinutes", UNSET)

        sap_hana_processing_options_model = cls(
            object_=object_,
            log_backup_mode=log_backup_mode,
            redo_logs_backup_period_minutes=redo_logs_backup_period_minutes,
        )

        sap_hana_processing_options_model.additional_properties = d
        return sap_hana_processing_options_model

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
