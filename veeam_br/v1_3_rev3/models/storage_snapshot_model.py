from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_snapshot_type import EStorageSnapshotType
from ..models.e_suspicious_activity_severity import ESuspiciousActivitySeverity
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageSnapshotModel")


@_attrs_define
class StorageSnapshotModel:
    """Storage snapshot.

    Attributes:
        id (UUID): Storage snapshot ID.
        name (str): Storage snapshot name on the storage system.
        volume_id (UUID): ID of the parent storage volume.
        creation_time (datetime.datetime): Date and time when the storage snapshot was created.
        size_bytes (int): Size of the storage snapshot in bytes, as reported by the storage system.
        vms_count (int): Number of VMs in the storage snapshot.
        type_ (EStorageSnapshotType): Storage snapshot type. `Regular` — snapshot on the storage system. `Archived` —
            snapshot moved to cold storage. `Unarchived` — archived snapshot returned to the storage system.
        immutability_expires_at (datetime.datetime | Unset): Date and time when the immutability of the storage snapshot
            expires. The response does not contain the property if the snapshot is not immutable.
        malware_status (ESuspiciousActivitySeverity | Unset): Malware status.
    """

    id: UUID
    name: str
    volume_id: UUID
    creation_time: datetime.datetime
    size_bytes: int
    vms_count: int
    type_: EStorageSnapshotType
    immutability_expires_at: datetime.datetime | Unset = UNSET
    malware_status: ESuspiciousActivitySeverity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        volume_id = str(self.volume_id)

        creation_time = self.creation_time.isoformat()

        size_bytes = self.size_bytes

        vms_count = self.vms_count

        type_ = self.type_.value

        immutability_expires_at: str | Unset = UNSET
        if not isinstance(self.immutability_expires_at, Unset):
            immutability_expires_at = self.immutability_expires_at.isoformat()

        malware_status: str | Unset = UNSET
        if not isinstance(self.malware_status, Unset):
            malware_status = self.malware_status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "volumeId": volume_id,
                "creationTime": creation_time,
                "sizeBytes": size_bytes,
                "vmsCount": vms_count,
                "type": type_,
            }
        )
        if immutability_expires_at is not UNSET:
            field_dict["immutabilityExpiresAt"] = immutability_expires_at
        if malware_status is not UNSET:
            field_dict["malwareStatus"] = malware_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        volume_id = UUID(d.pop("volumeId"))

        creation_time = datetime.datetime.fromisoformat(d.pop("creationTime"))

        size_bytes = d.pop("sizeBytes")

        vms_count = d.pop("vmsCount")

        type_ = EStorageSnapshotType(d.pop("type"))

        _immutability_expires_at = d.pop("immutabilityExpiresAt", UNSET)
        immutability_expires_at: datetime.datetime | Unset
        if isinstance(_immutability_expires_at, Unset):
            immutability_expires_at = UNSET
        else:
            immutability_expires_at = datetime.datetime.fromisoformat(
                _immutability_expires_at
            )

        _malware_status = d.pop("malwareStatus", UNSET)
        malware_status: ESuspiciousActivitySeverity | Unset
        if isinstance(_malware_status, Unset):
            malware_status = UNSET
        else:
            malware_status = ESuspiciousActivitySeverity(_malware_status)

        storage_snapshot_model = cls(
            id=id,
            name=name,
            volume_id=volume_id,
            creation_time=creation_time,
            size_bytes=size_bytes,
            vms_count=vms_count,
            type_=type_,
            immutability_expires_at=immutability_expires_at,
            malware_status=malware_status,
        )

        storage_snapshot_model.additional_properties = d
        return storage_snapshot_model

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
