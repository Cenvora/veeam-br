from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_databases_model import (
        ApplicationBackupPolicyDatabasesModel,
    )
    from ..models.backup_schedule_model import BackupScheduleModel


T = TypeVar("T", bound="ApplicationBackupPolicyCommonModel")


@_attrs_define
class ApplicationBackupPolicyCommonModel:
    """Properties common to every application backup policy.

    Attributes:
        description (str): Description of the job.
        databases (ApplicationBackupPolicyDatabasesModel): Objects included in and excluded from the backup policy
            scope.
        schedule (BackupScheduleModel | Unset): Job scheduling options.
    """

    description: str
    databases: ApplicationBackupPolicyDatabasesModel
    schedule: BackupScheduleModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        databases = self.databases.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "description": description,
                "databases": databases,
            }
        )
        if schedule is not UNSET:
            field_dict["schedule"] = schedule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_databases_model import (
            ApplicationBackupPolicyDatabasesModel,
        )
        from ..models.backup_schedule_model import BackupScheduleModel

        d = dict(src_dict)
        description = d.pop("description")

        databases = ApplicationBackupPolicyDatabasesModel.from_dict(d.pop("databases"))

        _schedule = d.pop("schedule", UNSET)
        schedule: BackupScheduleModel | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = BackupScheduleModel.from_dict(_schedule)

        application_backup_policy_common_model = cls(
            description=description,
            databases=databases,
            schedule=schedule,
        )

        application_backup_policy_common_model.additional_properties = d
        return application_backup_policy_common_model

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
