from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.e_suspicious_activity_severity import ESuspiciousActivitySeverity
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageVolumeModel")


@_attrs_define
class StorageVolumeModel:
    """Storage volume.

    Attributes:
        id (UUID): Storage volume ID.
        host_id (UUID): ID of the parent storage host.
        name (str): Storage volume name on the storage system.
        size_bytes (int): Storage volume capacity in bytes.
        snapshot_count (int): Number of snapshots of the storage volume.
        last_snapshot_at (datetime.datetime | Unset): Date and time when the latest snapshot of the storage volume was
            created. The response does not contain the property if the volume has no snapshots.
        malware_status (ESuspiciousActivitySeverity | Unset): Malware status.
    """

    id: UUID
    host_id: UUID
    name: str
    size_bytes: int
    snapshot_count: int
    last_snapshot_at: datetime.datetime | Unset = UNSET
    malware_status: ESuspiciousActivitySeverity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        host_id = str(self.host_id)

        name = self.name

        size_bytes = self.size_bytes

        snapshot_count = self.snapshot_count

        last_snapshot_at: str | Unset = UNSET
        if not isinstance(self.last_snapshot_at, Unset):
            last_snapshot_at = self.last_snapshot_at.isoformat()

        malware_status: str | Unset = UNSET
        if not isinstance(self.malware_status, Unset):
            malware_status = self.malware_status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "hostId": host_id,
                "name": name,
                "sizeBytes": size_bytes,
                "snapshotCount": snapshot_count,
            }
        )
        if last_snapshot_at is not UNSET:
            field_dict["lastSnapshotAt"] = last_snapshot_at
        if malware_status is not UNSET:
            field_dict["malwareStatus"] = malware_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        host_id = UUID(d.pop("hostId"))

        name = d.pop("name")

        size_bytes = d.pop("sizeBytes")

        snapshot_count = d.pop("snapshotCount")

        _last_snapshot_at = d.pop("lastSnapshotAt", UNSET)
        last_snapshot_at: datetime.datetime | Unset
        if isinstance(_last_snapshot_at, Unset):
            last_snapshot_at = UNSET
        else:
            last_snapshot_at = isoparse(_last_snapshot_at)

        _malware_status = d.pop("malwareStatus", UNSET)
        malware_status: ESuspiciousActivitySeverity | Unset
        if isinstance(_malware_status, Unset):
            malware_status = UNSET
        else:
            malware_status = ESuspiciousActivitySeverity(_malware_status)

        storage_volume_model = cls(
            id=id,
            host_id=host_id,
            name=name,
            size_bytes=size_bytes,
            snapshot_count=snapshot_count,
            last_snapshot_at=last_snapshot_at,
            malware_status=malware_status,
        )

        storage_volume_model.additional_properties = d
        return storage_volume_model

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
