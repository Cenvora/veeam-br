from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_type import EJobType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_databases_model import (
        ApplicationBackupPolicyDatabasesModel,
    )
    from ..models.backup_schedule_model import BackupScheduleModel
    from ..models.ms_sql_backup_policy_storage_model import (
        MsSqlBackupPolicyStorageModel,
    )
    from ..models.ms_sql_credentials_options_model import MsSqlCredentialsOptionsModel
    from ..models.ms_sql_processing_options_model import MsSqlProcessingOptionsModel


T = TypeVar("T", bound="MsSqlBackupPolicyJobModel")


@_attrs_define
class MsSqlBackupPolicyJobModel:
    """Microsoft SQL Server application backup policy.

    Attributes:
        id (UUID): Job ID.
        name (str): Name of the job.
        type_ (EJobType): Type of the job.
        description (str): Description of the job.
        databases (ApplicationBackupPolicyDatabasesModel): Objects included in and excluded from the backup policy
            scope.
        storage (MsSqlBackupPolicyStorageModel): Microsoft SQL Server application backup policy storage settings.
        is_disabled (bool | Unset): If `true`, the job is disabled.
        schedule (BackupScheduleModel | Unset): Job scheduling options.
        credentials (list[MsSqlCredentialsOptionsModel] | Unset): Credentials per Microsoft SQL Server instance.
        database_processing (list[MsSqlProcessingOptionsModel] | Unset): Per-object Microsoft SQL Server transaction log
            processing options.
    """

    id: UUID
    name: str
    type_: EJobType
    description: str
    databases: ApplicationBackupPolicyDatabasesModel
    storage: MsSqlBackupPolicyStorageModel
    is_disabled: bool | Unset = UNSET
    schedule: BackupScheduleModel | Unset = UNSET
    credentials: list[MsSqlCredentialsOptionsModel] | Unset = UNSET
    database_processing: list[MsSqlProcessingOptionsModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        description = self.description

        databases = self.databases.to_dict()

        storage = self.storage.to_dict()

        is_disabled = self.is_disabled

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        credentials: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.credentials, Unset):
            credentials = []
            for credentials_item_data in self.credentials:
                credentials_item = credentials_item_data.to_dict()
                credentials.append(credentials_item)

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
                "id": id,
                "name": name,
                "type": type_,
                "description": description,
                "databases": databases,
                "storage": storage,
            }
        )
        if is_disabled is not UNSET:
            field_dict["isDisabled"] = is_disabled
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
        if database_processing is not UNSET:
            field_dict["databaseProcessing"] = database_processing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_databases_model import (
            ApplicationBackupPolicyDatabasesModel,
        )
        from ..models.backup_schedule_model import BackupScheduleModel
        from ..models.ms_sql_backup_policy_storage_model import (
            MsSqlBackupPolicyStorageModel,
        )
        from ..models.ms_sql_credentials_options_model import (
            MsSqlCredentialsOptionsModel,
        )
        from ..models.ms_sql_processing_options_model import MsSqlProcessingOptionsModel

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = EJobType(d.pop("type"))

        description = d.pop("description")

        databases = ApplicationBackupPolicyDatabasesModel.from_dict(d.pop("databases"))

        storage = MsSqlBackupPolicyStorageModel.from_dict(d.pop("storage"))

        is_disabled = d.pop("isDisabled", UNSET)

        _schedule = d.pop("schedule", UNSET)
        schedule: BackupScheduleModel | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = BackupScheduleModel.from_dict(_schedule)

        _credentials = d.pop("credentials", UNSET)
        credentials: list[MsSqlCredentialsOptionsModel] | Unset = UNSET
        if _credentials is not UNSET:
            credentials = []
            for credentials_item_data in _credentials:
                credentials_item = MsSqlCredentialsOptionsModel.from_dict(
                    credentials_item_data
                )

                credentials.append(credentials_item)

        _database_processing = d.pop("databaseProcessing", UNSET)
        database_processing: list[MsSqlProcessingOptionsModel] | Unset = UNSET
        if _database_processing is not UNSET:
            database_processing = []
            for database_processing_item_data in _database_processing:
                database_processing_item = MsSqlProcessingOptionsModel.from_dict(
                    database_processing_item_data
                )

                database_processing.append(database_processing_item)

        ms_sql_backup_policy_job_model = cls(
            id=id,
            name=name,
            type_=type_,
            description=description,
            databases=databases,
            storage=storage,
            is_disabled=is_disabled,
            schedule=schedule,
            credentials=credentials,
            database_processing=database_processing,
        )

        ms_sql_backup_policy_job_model.additional_properties = d
        return ms_sql_backup_policy_job_model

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
