from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplicationBackupSnapshotSessionModel")


@_attrs_define
class ApplicationBackupSnapshotSessionModel:
    """Snapshot session.

    Attributes:
        id (UUID): Snapshot session ID.
        repository_id (UUID): ID of the application backup repository whose snapshot is being created.
        creation_time (datetime.datetime): Date and time when the session started, in UTC.
        is_completed (bool): If `true`, the session has finished. If `false`, the session is still in progress. If a
            finished session does not contain the `snapshotId` property, the session has failed.
        snapshot_id (UUID | Unset): ID of the created snapshot. The property is returned after the session completes
            successfully.
    """

    id: UUID
    repository_id: UUID
    creation_time: datetime.datetime
    is_completed: bool
    snapshot_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        repository_id = str(self.repository_id)

        creation_time = self.creation_time.isoformat()

        is_completed = self.is_completed

        snapshot_id: str | Unset = UNSET
        if not isinstance(self.snapshot_id, Unset):
            snapshot_id = str(self.snapshot_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "repositoryId": repository_id,
                "creationTime": creation_time,
                "isCompleted": is_completed,
            }
        )
        if snapshot_id is not UNSET:
            field_dict["snapshotId"] = snapshot_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        repository_id = UUID(d.pop("repositoryId"))

        creation_time = isoparse(d.pop("creationTime"))

        is_completed = d.pop("isCompleted")

        _snapshot_id = d.pop("snapshotId", UNSET)
        snapshot_id: UUID | Unset
        if isinstance(_snapshot_id, Unset):
            snapshot_id = UNSET
        else:
            snapshot_id = UUID(_snapshot_id)

        application_backup_snapshot_session_model = cls(
            id=id,
            repository_id=repository_id,
            creation_time=creation_time,
            is_completed=is_completed,
            snapshot_id=snapshot_id,
        )

        application_backup_snapshot_session_model.additional_properties = d
        return application_backup_snapshot_session_model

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
