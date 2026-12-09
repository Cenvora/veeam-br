from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_backup_file_gfs_period import EBackupFileGFSPeriod
from ..models.e_backup_file_state import EBackupFileState
from ..models.e_restore_point_type import ERestorePointType
from ..models.e_suspicious_activity_severity import ESuspiciousActivitySeverity
from ..types import UNSET, Unset

T = TypeVar("T", bound="BackupFileModel")


@_attrs_define
class BackupFileModel:
    """Backup file.

    Attributes:
        id (UUID): Backup file ID.
        name (str): Path of the backup file.
        backup_id (UUID): Backup ID.
        object_ids (list[UUID]): Array of IDs of the backup objects associated with the backup file.
        data_size (int): Amount of data in bytes, before compression and deduplication.
        backup_size (int): Actual, physical amount of data in bytes, stored in the repository after compression and
            deduplication.
        dedup_ratio (int): Deduplication ratio of the backup file.
        compress_ratio (int): Compression ratio of the backup file.
        creation_time (datetime.datetime): Date and time the backup file was created.
        restore_point_ids (list[UUID] | Unset): Array of IDs of the restore points associated with the backup file.
        data_reduction (float | Unset): Data reduction ratio of the backup file: the deduplication ratio multiplied by
            the compression ratio. The response does not contain the property if the backup size is zero.
        gfs_periods (list[EBackupFileGFSPeriod] | Unset): Array of GFS flags assigned to the backup file.
        severity (ESuspiciousActivitySeverity | Unset): Malware status.
        retain_until (datetime.datetime | Unset): Date and time until which the retention policy keeps the restore
            point. The response does not contain the property if the retention of the restore point does not expire.
        immutable_until (datetime.datetime | Unset): Date and time until which the backup file is immutable. The
            response does not contain the property if the backup file is not immutable.
        state (EBackupFileState | Unset): State of the backup file.
        type_ (ERestorePointType | Unset): Restore point type.
    """

    id: UUID
    name: str
    backup_id: UUID
    object_ids: list[UUID]
    data_size: int
    backup_size: int
    dedup_ratio: int
    compress_ratio: int
    creation_time: datetime.datetime
    restore_point_ids: list[UUID] | Unset = UNSET
    data_reduction: float | Unset = UNSET
    gfs_periods: list[EBackupFileGFSPeriod] | Unset = UNSET
    severity: ESuspiciousActivitySeverity | Unset = UNSET
    retain_until: datetime.datetime | Unset = UNSET
    immutable_until: datetime.datetime | Unset = UNSET
    state: EBackupFileState | Unset = UNSET
    type_: ERestorePointType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        backup_id = str(self.backup_id)

        object_ids = []
        for object_ids_item_data in self.object_ids:
            object_ids_item = str(object_ids_item_data)
            object_ids.append(object_ids_item)

        data_size = self.data_size

        backup_size = self.backup_size

        dedup_ratio = self.dedup_ratio

        compress_ratio = self.compress_ratio

        creation_time = self.creation_time.isoformat()

        restore_point_ids: list[str] | Unset = UNSET
        if not isinstance(self.restore_point_ids, Unset):
            restore_point_ids = []
            for restore_point_ids_item_data in self.restore_point_ids:
                restore_point_ids_item = str(restore_point_ids_item_data)
                restore_point_ids.append(restore_point_ids_item)

        data_reduction = self.data_reduction

        gfs_periods: list[str] | Unset = UNSET
        if not isinstance(self.gfs_periods, Unset):
            gfs_periods = []
            for gfs_periods_item_data in self.gfs_periods:
                gfs_periods_item = gfs_periods_item_data.value
                gfs_periods.append(gfs_periods_item)

        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity.value

        retain_until: str | Unset = UNSET
        if not isinstance(self.retain_until, Unset):
            retain_until = self.retain_until.isoformat()

        immutable_until: str | Unset = UNSET
        if not isinstance(self.immutable_until, Unset):
            immutable_until = self.immutable_until.isoformat()

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "backupId": backup_id,
                "objectIds": object_ids,
                "dataSize": data_size,
                "backupSize": backup_size,
                "dedupRatio": dedup_ratio,
                "compressRatio": compress_ratio,
                "creationTime": creation_time,
            }
        )
        if restore_point_ids is not UNSET:
            field_dict["restorePointIds"] = restore_point_ids
        if data_reduction is not UNSET:
            field_dict["dataReduction"] = data_reduction
        if gfs_periods is not UNSET:
            field_dict["gfsPeriods"] = gfs_periods
        if severity is not UNSET:
            field_dict["severity"] = severity
        if retain_until is not UNSET:
            field_dict["retainUntil"] = retain_until
        if immutable_until is not UNSET:
            field_dict["immutableUntil"] = immutable_until
        if state is not UNSET:
            field_dict["state"] = state
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        backup_id = UUID(d.pop("backupId"))

        object_ids = []
        _object_ids = d.pop("objectIds")
        for object_ids_item_data in _object_ids:
            object_ids_item = UUID(object_ids_item_data)

            object_ids.append(object_ids_item)

        data_size = d.pop("dataSize")

        backup_size = d.pop("backupSize")

        dedup_ratio = d.pop("dedupRatio")

        compress_ratio = d.pop("compressRatio")

        creation_time = datetime.datetime.fromisoformat(d.pop("creationTime"))

        _restore_point_ids = d.pop("restorePointIds", UNSET)
        restore_point_ids: list[UUID] | Unset = UNSET
        if _restore_point_ids is not UNSET:
            restore_point_ids = []
            for restore_point_ids_item_data in _restore_point_ids:
                restore_point_ids_item = UUID(restore_point_ids_item_data)

                restore_point_ids.append(restore_point_ids_item)

        data_reduction = d.pop("dataReduction", UNSET)

        _gfs_periods = d.pop("gfsPeriods", UNSET)
        gfs_periods: list[EBackupFileGFSPeriod] | Unset = UNSET
        if _gfs_periods is not UNSET:
            gfs_periods = []
            for gfs_periods_item_data in _gfs_periods:
                gfs_periods_item = EBackupFileGFSPeriod(gfs_periods_item_data)

                gfs_periods.append(gfs_periods_item)

        _severity = d.pop("severity", UNSET)
        severity: ESuspiciousActivitySeverity | Unset
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = ESuspiciousActivitySeverity(_severity)

        _retain_until = d.pop("retainUntil", UNSET)
        retain_until: datetime.datetime | Unset
        if isinstance(_retain_until, Unset):
            retain_until = UNSET
        else:
            retain_until = datetime.datetime.fromisoformat(_retain_until)

        _immutable_until = d.pop("immutableUntil", UNSET)
        immutable_until: datetime.datetime | Unset
        if isinstance(_immutable_until, Unset):
            immutable_until = UNSET
        else:
            immutable_until = datetime.datetime.fromisoformat(_immutable_until)

        _state = d.pop("state", UNSET)
        state: EBackupFileState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = EBackupFileState(_state)

        _type_ = d.pop("type", UNSET)
        type_: ERestorePointType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ERestorePointType(_type_)

        backup_file_model = cls(
            id=id,
            name=name,
            backup_id=backup_id,
            object_ids=object_ids,
            data_size=data_size,
            backup_size=backup_size,
            dedup_ratio=dedup_ratio,
            compress_ratio=compress_ratio,
            creation_time=creation_time,
            restore_point_ids=restore_point_ids,
            data_reduction=data_reduction,
            gfs_periods=gfs_periods,
            severity=severity,
            retain_until=retain_until,
            immutable_until=immutable_until,
            state=state,
            type_=type_,
        )

        backup_file_model.additional_properties = d
        return backup_file_model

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
