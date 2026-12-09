from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.e_platform_type import EPlatformType
from ..models.e_replica_state import EReplicaState
from ..models.e_replica_type import EReplicaType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReplicaModel")


@_attrs_define
class ReplicaModel:
    """Replica.

    Attributes:
        id (UUID): ID of the replica.
        type_ (EReplicaType): Replica type.
        name (str): Name of the job that created the replica.
        platform_name (EPlatformType): Platform type.<p>`Test` is the platform of SureBackup content scan job
            (`SureBackupContentScan`) — backup verification and content scanning with antivirus software or YARA rules.</p>
        creation_time (datetime.datetime): Date and time when the replica was created.
        state (EReplicaState): Replica state.
        restore_points_count (int): Number of restore points of the replica. For CDP replicas, the number includes only
            long-term restore points.
        replica_size_bytes (int): Size of the replica in bytes.
        job_id (UUID | Unset): ID of the job that created the replica.
        policy_unique_id (str | Unset): Unique ID of the retention policy.
        platform_id (UUID | Unset): ID of the platform of the replica resource.
    """

    id: UUID
    type_: EReplicaType
    name: str
    platform_name: EPlatformType
    creation_time: datetime.datetime
    state: EReplicaState
    restore_points_count: int
    replica_size_bytes: int
    job_id: UUID | Unset = UNSET
    policy_unique_id: str | Unset = UNSET
    platform_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        type_ = self.type_.value

        name = self.name

        platform_name = self.platform_name.value

        creation_time = self.creation_time.isoformat()

        state = self.state.value

        restore_points_count = self.restore_points_count

        replica_size_bytes = self.replica_size_bytes

        job_id: str | Unset = UNSET
        if not isinstance(self.job_id, Unset):
            job_id = str(self.job_id)

        policy_unique_id = self.policy_unique_id

        platform_id: str | Unset = UNSET
        if not isinstance(self.platform_id, Unset):
            platform_id = str(self.platform_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "name": name,
                "platformName": platform_name,
                "creationTime": creation_time,
                "state": state,
                "restorePointsCount": restore_points_count,
                "replicaSizeBytes": replica_size_bytes,
            }
        )
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if policy_unique_id is not UNSET:
            field_dict["policyUniqueId"] = policy_unique_id
        if platform_id is not UNSET:
            field_dict["platformId"] = platform_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        type_ = EReplicaType(d.pop("type"))

        name = d.pop("name")

        platform_name = EPlatformType(d.pop("platformName"))

        creation_time = isoparse(d.pop("creationTime"))

        state = EReplicaState(d.pop("state"))

        restore_points_count = d.pop("restorePointsCount")

        replica_size_bytes = d.pop("replicaSizeBytes")

        _job_id = d.pop("jobId", UNSET)
        job_id: UUID | Unset
        if isinstance(_job_id, Unset):
            job_id = UNSET
        else:
            job_id = UUID(_job_id)

        policy_unique_id = d.pop("policyUniqueId", UNSET)

        _platform_id = d.pop("platformId", UNSET)
        platform_id: UUID | Unset
        if isinstance(_platform_id, Unset):
            platform_id = UNSET
        else:
            platform_id = UUID(_platform_id)

        replica_model = cls(
            id=id,
            type_=type_,
            name=name,
            platform_name=platform_name,
            creation_time=creation_time,
            state=state,
            restore_points_count=restore_points_count,
            replica_size_bytes=replica_size_bytes,
            job_id=job_id,
            policy_unique_id=policy_unique_id,
            platform_id=platform_id,
        )

        replica_model.additional_properties = d
        return replica_model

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
