from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_type import EJobType
from ..models.e_mac_backup_job_mode import EMacBackupJobMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_backup_policy_storage_model import AgentBackupPolicyStorageModel
    from ..models.agent_object_model import AgentObjectModel
    from ..models.backup_schedule_model_daily import BackupScheduleModelDaily
    from ..models.mac_agent_backup_job_files_model import MacAgentBackupJobFilesModel
    from ..models.mac_agent_backup_job_guest_processing_model import (
        MacAgentBackupJobGuestProcessingModel,
    )


T = TypeVar("T", bound="MacAgentManagementBackupWorkstationPolicyModel")


@_attrs_define
class MacAgentManagementBackupWorkstationPolicyModel:
    """Backup policy settings for Veeam Agent for Mac. The settings apply to the `workstation` protected computer type.

    Attributes:
        id (UUID): Job ID.
        name (str): Name of the job.
        type_ (EJobType): Type of the job.
        description (str): Description of the job.
        backup_mode (EMacBackupJobMode): Backup mode of the Veeam Agent for Mac backup policy.

            | Enum Value | Description |
            |---|---|
            | UserData | Veeam Agent for Mac backs up all data from home directories of all users. |
            | Custom | Veeam Agent for Mac backs up the custom scope specified in the `files` property: personal files of
            users, directories, mount points and volumes. |
        storage (AgentBackupPolicyStorageModel): Backup policy storage settings
        is_disabled (bool | Unset): If `true`, the job is disabled.
        computers (list[AgentObjectModel] | Unset): Array of protected Mac computers and protection groups added to the
            policy.
        include_usb_drives (bool | Unset): If `true`, Veeam Agent for Mac includes in the backup all external USB drives
            mounted within the Users folder at the time the backup policy starts.
        files (MacAgentBackupJobFilesModel | Unset): Backup scope settings for a Veeam Agent for Mac backup policy. The
            settings apply only if `backupMode` is `Custom`. In the `UserData` backup mode, the policy backs up all data
            from home directories of all users, and Veeam Backup & Replication saves these settings without applying them.
        guest_processing (MacAgentBackupJobGuestProcessingModel | Unset): Guest processing settings for a Veeam Agent
            for Mac backup policy. Veeam Agent for Mac supports pre-job and post-job scripts for each computer. Guest file
            system indexing is not available.
        schedule (BackupScheduleModelDaily | Unset): Job scheduling options - Daily.
    """

    id: UUID
    name: str
    type_: EJobType
    description: str
    backup_mode: EMacBackupJobMode
    storage: AgentBackupPolicyStorageModel
    is_disabled: bool | Unset = UNSET
    computers: list[AgentObjectModel] | Unset = UNSET
    include_usb_drives: bool | Unset = UNSET
    files: MacAgentBackupJobFilesModel | Unset = UNSET
    guest_processing: MacAgentBackupJobGuestProcessingModel | Unset = UNSET
    schedule: BackupScheduleModelDaily | Unset = UNSET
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

        include_usb_drives = self.include_usb_drives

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
        if include_usb_drives is not UNSET:
            field_dict["includeUsbDrives"] = include_usb_drives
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
        from ..models.backup_schedule_model_daily import BackupScheduleModelDaily
        from ..models.mac_agent_backup_job_files_model import (
            MacAgentBackupJobFilesModel,
        )
        from ..models.mac_agent_backup_job_guest_processing_model import (
            MacAgentBackupJobGuestProcessingModel,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = EJobType(d.pop("type"))

        description = d.pop("description")

        backup_mode = EMacBackupJobMode(d.pop("backupMode"))

        storage = AgentBackupPolicyStorageModel.from_dict(d.pop("storage"))

        is_disabled = d.pop("isDisabled", UNSET)

        _computers = d.pop("computers", UNSET)
        computers: list[AgentObjectModel] | Unset = UNSET
        if _computers is not UNSET:
            computers = []
            for computers_item_data in _computers:
                computers_item = AgentObjectModel.from_dict(computers_item_data)

                computers.append(computers_item)

        include_usb_drives = d.pop("includeUsbDrives", UNSET)

        _files = d.pop("files", UNSET)
        files: MacAgentBackupJobFilesModel | Unset
        if isinstance(_files, Unset):
            files = UNSET
        else:
            files = MacAgentBackupJobFilesModel.from_dict(_files)

        _guest_processing = d.pop("guestProcessing", UNSET)
        guest_processing: MacAgentBackupJobGuestProcessingModel | Unset
        if isinstance(_guest_processing, Unset):
            guest_processing = UNSET
        else:
            guest_processing = MacAgentBackupJobGuestProcessingModel.from_dict(
                _guest_processing
            )

        _schedule = d.pop("schedule", UNSET)
        schedule: BackupScheduleModelDaily | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = BackupScheduleModelDaily.from_dict(_schedule)

        mac_agent_management_backup_workstation_policy_model = cls(
            id=id,
            name=name,
            type_=type_,
            description=description,
            backup_mode=backup_mode,
            storage=storage,
            is_disabled=is_disabled,
            computers=computers,
            include_usb_drives=include_usb_drives,
            files=files,
            guest_processing=guest_processing,
            schedule=schedule,
        )

        mac_agent_management_backup_workstation_policy_model.additional_properties = d
        return mac_agent_management_backup_workstation_policy_model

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
