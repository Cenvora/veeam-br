from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_oracle_rman_archived_logs_action import EOracleRmanArchivedLogsAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_object_model import (
        ApplicationBackupPolicyObjectModel,
    )
    from ..models.pluggable_databases_options_model import (
        PluggableDatabasesOptionsModel,
    )


T = TypeVar("T", bound="OracleRmanProcessingOptionsModel")


@_attrs_define
class OracleRmanProcessingOptionsModel:
    """Oracle RMAN database processing options for individual objects, including the credentials used to connect to the
    object. The object must be within the policy scope, but you do not need to add it to `databases.includes`. Veeam
    Backup & Replication identifies the object by `object.id` within the policy scope and ignores `object.type` and
    `object.parentContainerId`. The `pluggableDatabases` property applies only to `OracleDatabase` objects. For other
    object types, Veeam Backup & Replication rejects the property in requests, and the response does not contain it.

        Attributes:
            object_ (ApplicationBackupPolicyObjectModel): Inventory object of an application backup policy: an object of the
                backup scope, or an object that has its own credentials or processing options. In requests, Veeam Backup &
                Replication identifies the object by `id` and ignores `type`. The response always contains `type`.
            credentials_id (UUID | Unset): ID of the credentials of the OS account used to connect to the object. To get the
                ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
            db_credentials_id (UUID | Unset): ID of the credentials of the Oracle account used to connect to the database.
                If omitted, OS authentication is used. To get the ID, run the [Get All
                Credentials](Credentials#operation/GetAllCreds) request.
            archived_logs_action (EOracleRmanArchivedLogsAction | Unset): Action performed on archived redo logs on the
                source after the backup.

                | Enum Value | Description |
                |---|---|
                | Keep | Archived redo logs are kept on the source. |
                | Delete | Archived redo logs that were backed up are removed from the source. |
            archived_logs_backup_period_minutes (int | Unset): Frequency of archived redo log backups, in minutes.
            parallel_channels_count (int | Unset): Number of RMAN channels used in parallel to process the object.
            pluggable_databases (PluggableDatabasesOptionsModel | Unset): Oracle pluggable database (PDB) processing scope
                of a container database. If you change the processing mode, Veeam Backup & Replication keeps both lists of PDB
                names but applies only the list that matches `processingMode`.
    """

    object_: ApplicationBackupPolicyObjectModel
    credentials_id: UUID | Unset = UNSET
    db_credentials_id: UUID | Unset = UNSET
    archived_logs_action: EOracleRmanArchivedLogsAction | Unset = UNSET
    archived_logs_backup_period_minutes: int | Unset = UNSET
    parallel_channels_count: int | Unset = UNSET
    pluggable_databases: PluggableDatabasesOptionsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.to_dict()

        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        db_credentials_id: str | Unset = UNSET
        if not isinstance(self.db_credentials_id, Unset):
            db_credentials_id = str(self.db_credentials_id)

        archived_logs_action: str | Unset = UNSET
        if not isinstance(self.archived_logs_action, Unset):
            archived_logs_action = self.archived_logs_action.value

        archived_logs_backup_period_minutes = self.archived_logs_backup_period_minutes

        parallel_channels_count = self.parallel_channels_count

        pluggable_databases: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pluggable_databases, Unset):
            pluggable_databases = self.pluggable_databases.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
            }
        )
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id
        if db_credentials_id is not UNSET:
            field_dict["dbCredentialsId"] = db_credentials_id
        if archived_logs_action is not UNSET:
            field_dict["archivedLogsAction"] = archived_logs_action
        if archived_logs_backup_period_minutes is not UNSET:
            field_dict["archivedLogsBackupPeriodMinutes"] = (
                archived_logs_backup_period_minutes
            )
        if parallel_channels_count is not UNSET:
            field_dict["parallelChannelsCount"] = parallel_channels_count
        if pluggable_databases is not UNSET:
            field_dict["pluggableDatabases"] = pluggable_databases

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_object_model import (
            ApplicationBackupPolicyObjectModel,
        )
        from ..models.pluggable_databases_options_model import (
            PluggableDatabasesOptionsModel,
        )

        d = dict(src_dict)
        object_ = ApplicationBackupPolicyObjectModel.from_dict(d.pop("object"))

        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        _db_credentials_id = d.pop("dbCredentialsId", UNSET)
        db_credentials_id: UUID | Unset
        if isinstance(_db_credentials_id, Unset):
            db_credentials_id = UNSET
        else:
            db_credentials_id = UUID(_db_credentials_id)

        _archived_logs_action = d.pop("archivedLogsAction", UNSET)
        archived_logs_action: EOracleRmanArchivedLogsAction | Unset
        if isinstance(_archived_logs_action, Unset):
            archived_logs_action = UNSET
        else:
            archived_logs_action = EOracleRmanArchivedLogsAction(_archived_logs_action)

        archived_logs_backup_period_minutes = d.pop(
            "archivedLogsBackupPeriodMinutes", UNSET
        )

        parallel_channels_count = d.pop("parallelChannelsCount", UNSET)

        _pluggable_databases = d.pop("pluggableDatabases", UNSET)
        pluggable_databases: PluggableDatabasesOptionsModel | Unset
        if isinstance(_pluggable_databases, Unset):
            pluggable_databases = UNSET
        else:
            pluggable_databases = PluggableDatabasesOptionsModel.from_dict(
                _pluggable_databases
            )

        oracle_rman_processing_options_model = cls(
            object_=object_,
            credentials_id=credentials_id,
            db_credentials_id=db_credentials_id,
            archived_logs_action=archived_logs_action,
            archived_logs_backup_period_minutes=archived_logs_backup_period_minutes,
            parallel_channels_count=parallel_channels_count,
            pluggable_databases=pluggable_databases,
        )

        oracle_rman_processing_options_model.additional_properties = d
        return oracle_rman_processing_options_model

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
