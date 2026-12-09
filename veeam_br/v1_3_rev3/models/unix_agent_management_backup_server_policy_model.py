from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_type import EJobType
from ..models.e_unix_backup_job_mode import EUnixBackupJobMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_backup_policy_storage_model import AgentBackupPolicyStorageModel
    from ..models.agent_object_model import AgentObjectModel
    from ..models.backup_schedule_model import BackupScheduleModel
    from ..models.linux_agent_backup_job_files_model import (
        LinuxAgentBackupJobFilesModel,
    )
    from ..models.unix_agent_backup_job_guest_processing_model import (
        UnixAgentBackupJobGuestProcessingModel,
    )


T = TypeVar("T", bound="UnixAgentManagementBackupServerPolicyModel")


@_attrs_define
class UnixAgentManagementBackupServerPolicyModel:
    """Backup policy settings for Veeam Agent for Unix (IBM AIX and Oracle Solaris). The settings apply to the `server`
    protected computer type. Veeam Agent for Unix creates only file-level backups: the policy backs up either the entire
    machine or a custom scope.

        Attributes:
            id (UUID): Job ID.
            name (str): Name of the job.
            type_ (EJobType): Type of the job.
            description (str): Description of the job.
            backup_mode (EUnixBackupJobMode): Backup mode of the Veeam Agent for Unix (IBM AIX and Oracle Solaris) backup
                job or backup policy. Volume-level backup is not available.

                | Enum Value | Description |
                |---|---|
                | EntireMachine | Veeam Agent for Unix backs up the entire machine at the file level. Network file systems are
                excluded automatically. |
                | Custom | Veeam Agent for Unix backs up a custom file system scope. |
            storage (AgentBackupPolicyStorageModel): Backup policy storage settings
            is_disabled (bool | Unset): If `true`, the job is disabled.
            computers (list[AgentObjectModel] | Unset): Array of protected computers. Active Directory objects are not
                supported for Unix agents.
            files (LinuxAgentBackupJobFilesModel | Unset): Backup scope settings for Veeam Agent for Linux backup jobs.
            guest_processing (UnixAgentBackupJobGuestProcessingModel | Unset): Guest processing settings for Veeam Agent for
                Unix (IBM AIX and Oracle Solaris). Veeam Agent for Unix supports guest file system indexing and pre-job and
                post-job scripts for each computer. Application-aware processing of databases and guest OS credentials are not
                available.
            schedule (BackupScheduleModel | Unset): Job scheduling options.
    """

    id: UUID
    name: str
    type_: EJobType
    description: str
    backup_mode: EUnixBackupJobMode
    storage: AgentBackupPolicyStorageModel
    is_disabled: bool | Unset = UNSET
    computers: list[AgentObjectModel] | Unset = UNSET
    files: LinuxAgentBackupJobFilesModel | Unset = UNSET
    guest_processing: UnixAgentBackupJobGuestProcessingModel | Unset = UNSET
    schedule: BackupScheduleModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        description = self.description

        backup_mode = self.backup_mode.value

        storage = self.storage.to_dict()

        is_disabled = self.is_disabled

        computers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.computers, Unset):
            computers = []
            for computers_item_data in self.computers:
                computers_item = computers_item_data.to_dict()
                computers.append(computers_item)

        files: dict[str, Any] | Unset = UNSET
        if not isinstance(self.files, Unset):
            files = self.files.to_dict()

        guest_processing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.guest_processing, Unset):
            guest_processing = self.guest_processing.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
                "description": description,
                "backupMode": backup_mode,
                "storage": storage,
            }
        )
        if is_disabled is not UNSET:
            field_dict["isDisabled"] = is_disabled
        if computers is not UNSET:
            field_dict["computers"] = computers
        if files is not UNSET:
            field_dict["files"] = files
        if guest_processing is not UNSET:
            field_dict["guestProcessing"] = guest_processing
        if schedule is not UNSET:
            field_dict["schedule"] = schedule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agent_backup_policy_storage_model import (
            AgentBackupPolicyStorageModel,
        )
        from ..models.agent_object_model import AgentObjectModel
        from ..models.backup_schedule_model import BackupScheduleModel
        from ..models.linux_agent_backup_job_files_model import (
            LinuxAgentBackupJobFilesModel,
        )
        from ..models.unix_agent_backup_job_guest_processing_model import (
            UnixAgentBackupJobGuestProcessingModel,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = EJobType(d.pop("type"))

        description = d.pop("description")

        backup_mode = EUnixBackupJobMode(d.pop("backupMode"))

        storage = AgentBackupPolicyStorageModel.from_dict(d.pop("storage"))

        is_disabled = d.pop("isDisabled", UNSET)

        _computers = d.pop("computers", UNSET)
        computers: list[AgentObjectModel] | Unset = UNSET
        if _computers is not UNSET:
            computers = []
            for computers_item_data in _computers:
                computers_item = AgentObjectModel.from_dict(computers_item_data)

                computers.append(computers_item)

        _files = d.pop("files", UNSET)
        files: LinuxAgentBackupJobFilesModel | Unset
        if isinstance(_files, Unset):
            files = UNSET
        else:
            files = LinuxAgentBackupJobFilesModel.from_dict(_files)

        _guest_processing = d.pop("guestProcessing", UNSET)
        guest_processing: UnixAgentBackupJobGuestProcessingModel | Unset
        if isinstance(_guest_processing, Unset):
            guest_processing = UNSET
        else:
            guest_processing = UnixAgentBackupJobGuestProcessingModel.from_dict(
                _guest_processing
            )

        _schedule = d.pop("schedule", UNSET)
        schedule: BackupScheduleModel | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = BackupScheduleModel.from_dict(_schedule)

        unix_agent_management_backup_server_policy_model = cls(
            id=id,
            name=name,
            type_=type_,
            description=description,
            backup_mode=backup_mode,
            storage=storage,
            is_disabled=is_disabled,
            computers=computers,
            files=files,
            guest_processing=guest_processing,
            schedule=schedule,
        )

        unix_agent_management_backup_server_policy_model.additional_properties = d
        return unix_agent_management_backup_server_policy_model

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
