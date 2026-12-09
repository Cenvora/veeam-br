from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_type import EJobType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_databases_model import (
        ApplicationBackupPolicyDatabasesModel,
    )
    from ..models.backup_schedule_model import BackupScheduleModel
    from ..models.oracle_rman_backup_policy_storage_model import (
        OracleRmanBackupPolicyStorageModel,
    )
    from ..models.oracle_rman_processing_options_model import (
        OracleRmanProcessingOptionsModel,
    )


T = TypeVar("T", bound="OracleRmanBackupPolicyJobSpec")


@_attrs_define
class OracleRmanBackupPolicyJobSpec:
    """Oracle RMAN application backup policy settings.

    Attributes:
        name (str): Name of the job.
        type_ (EJobType): Type of the job.
        description (str): Description of the job.
        databases (ApplicationBackupPolicyDatabasesModel): Objects included in and excluded from the backup policy
            scope.
        storage (OracleRmanBackupPolicyStorageModel): Oracle RMAN application backup policy storage settings.
        schedule (BackupScheduleModel | Unset): Job scheduling options.
        database_processing (list[OracleRmanProcessingOptionsModel] | Unset): Oracle RMAN database processing options
            for individual objects, including the credentials used to connect to the object. The objects must be within the
            policy scope, but you do not need to add them to `databases.includes`. Each object in `databases.includes` must
            have an entry, and each entry must contain `credentialsId`. An object without its own entry uses the settings of
            the nearest parent object that has an entry.
    """

    name: str
    type_: EJobType
    description: str
    databases: ApplicationBackupPolicyDatabasesModel
    storage: OracleRmanBackupPolicyStorageModel
    schedule: BackupScheduleModel | Unset = UNSET
    database_processing: list[OracleRmanProcessingOptionsModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        description = self.description

        databases = self.databases.to_dict()

        storage = self.storage.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        database_processing: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.database_processing, Unset):
            database_processing = []
            for database_processing_item_data in self.database_processing:
                database_processing_item = database_processing_item_data.to_dict()
                database_processing.append(database_processing_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
                "description": description,
                "databases": databases,
                "storage": storage,
            }
        )
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if database_processing is not UNSET:
            field_dict["databaseProcessing"] = database_processing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_databases_model import (
            ApplicationBackupPolicyDatabasesModel,
        )
        from ..models.backup_schedule_model import BackupScheduleModel
        from ..models.oracle_rman_backup_policy_storage_model import (
            OracleRmanBackupPolicyStorageModel,
        )
        from ..models.oracle_rman_processing_options_model import (
            OracleRmanProcessingOptionsModel,
        )

        d = dict(src_dict)
        name = d.pop("name")

        type_ = EJobType(d.pop("type"))

        description = d.pop("description")

        databases = ApplicationBackupPolicyDatabasesModel.from_dict(d.pop("databases"))

        storage = OracleRmanBackupPolicyStorageModel.from_dict(d.pop("storage"))

        _schedule = d.pop("schedule", UNSET)
        schedule: BackupScheduleModel | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = BackupScheduleModel.from_dict(_schedule)

        _database_processing = d.pop("databaseProcessing", UNSET)
        database_processing: list[OracleRmanProcessingOptionsModel] | Unset = UNSET
        if _database_processing is not UNSET:
            database_processing = []
            for database_processing_item_data in _database_processing:
                database_processing_item = OracleRmanProcessingOptionsModel.from_dict(
                    database_processing_item_data
                )

                database_processing.append(database_processing_item)

        oracle_rman_backup_policy_job_spec = cls(
            name=name,
            type_=type_,
            description=description,
            databases=databases,
            storage=storage,
            schedule=schedule,
            database_processing=database_processing,
        )

        oracle_rman_backup_policy_job_spec.additional_properties = d
        return oracle_rman_backup_policy_job_spec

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
