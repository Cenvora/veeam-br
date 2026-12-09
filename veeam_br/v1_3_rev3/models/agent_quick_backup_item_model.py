from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_agent_quick_backup_status import EAgentQuickBackupStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentQuickBackupItemModel")


@_attrs_define
class AgentQuickBackupItemModel:
    """Quick backup result of an agent-managed machine.

    Attributes:
        object_id (UUID): ID of the agent-managed machine, as specified in the request.
        status (EAgentQuickBackupStatus): Quick backup status of an agent-managed machine.

            | Enum Value | Description |
            |---|---|
            | Queued | Quick backup has been queued for the machine. |
            | BackupJobInProgress | The backup job that includes the machine is already running. |
            | BackupJobNotFound | No backup job includes the machine. |
            | FullBackupNotFound | The machine has no full restore point. |
            | InvalidEncryptionState | An active full backup is required because encryption settings of the job have
            changed. |
        job_id (UUID | Unset): ID of the agent backup job that has queued the machine for quick backup. The response
            contains the ID only if `status` is `Queued`.
        message (str | Unset): Message that explains the quick backup status of the machine.
    """

    object_id: UUID
    status: EAgentQuickBackupStatus
    job_id: UUID | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_id = str(self.object_id)

        status = self.status.value

        job_id: str | Unset = UNSET
        if not isinstance(self.job_id, Unset):
            job_id = str(self.job_id)

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objectId": object_id,
                "status": status,
            }
        )
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_id = UUID(d.pop("objectId"))

        status = EAgentQuickBackupStatus(d.pop("status"))

        _job_id = d.pop("jobId", UNSET)
        job_id: UUID | Unset
        if isinstance(_job_id, Unset):
            job_id = UNSET
        else:
            job_id = UUID(_job_id)

        message = d.pop("message", UNSET)

        agent_quick_backup_item_model = cls(
            object_id=object_id,
            status=status,
            job_id=job_id,
            message=message,
        )

        agent_quick_backup_item_model.additional_properties = d
        return agent_quick_backup_item_model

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
