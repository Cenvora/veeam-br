from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cdp_failover_restriction_type import ECdpFailoverRestrictionType
from ..models.e_cdp_replica_type import ECdpReplicaType
from ..models.e_platform_type import EPlatformType
from ..models.e_replica_state import EReplicaState
from ..models.e_replica_type import EReplicaType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel


T = TypeVar("T", bound="CdpReplicaModel")


@_attrs_define
class CdpReplicaModel:
    """CDP replica.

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
        cdp_replica_type (ECdpReplicaType): CDP replica type.
        job_id (UUID | Unset): ID of the job that created the replica.
        policy_unique_id (str | Unset): Unique ID of the retention policy.
        platform_id (UUID | Unset): ID of the platform of the replica resource.
        last_point_creation_time (datetime.datetime | Unset): Date and time when the last long-term restore point was
            created.
        failover_restriction_type (ECdpFailoverRestrictionType | Unset): Failover restriction type.

            | Enum Value | Description |
            |---|---|
            | Unrestricted | The replica is in the regular failover state. Replication is stopped. |
            | Restricted | The replica is in the test failover state. Replication continues. You cannot fail back or
            permanently fail over the replica. |
        original_location (InventoryObjectModel | Unset): Inventory object properties.
        replica_location (InventoryObjectModel | Unset): Inventory object properties.
    """

    id: UUID
    type_: EReplicaType
    name: str
    platform_name: EPlatformType
    creation_time: datetime.datetime
    state: EReplicaState
    restore_points_count: int
    replica_size_bytes: int
    cdp_replica_type: ECdpReplicaType
    job_id: UUID | Unset = UNSET
    policy_unique_id: str | Unset = UNSET
    platform_id: UUID | Unset = UNSET
    last_point_creation_time: datetime.datetime | Unset = UNSET
    failover_restriction_type: ECdpFailoverRestrictionType | Unset = UNSET
    original_location: InventoryObjectModel | Unset = UNSET
    replica_location: InventoryObjectModel | Unset = UNSET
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

        cdp_replica_type = self.cdp_replica_type.value

        job_id: str | Unset = UNSET
        if not isinstance(self.job_id, Unset):
            job_id = str(self.job_id)

        policy_unique_id = self.policy_unique_id

        platform_id: str | Unset = UNSET
        if not isinstance(self.platform_id, Unset):
            platform_id = str(self.platform_id)

        last_point_creation_time: str | Unset = UNSET
        if not isinstance(self.last_point_creation_time, Unset):
            last_point_creation_time = self.last_point_creation_time.isoformat()

        failover_restriction_type: str | Unset = UNSET
        if not isinstance(self.failover_restriction_type, Unset):
            failover_restriction_type = self.failover_restriction_type.value

        original_location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.original_location, Unset):
            original_location = self.original_location.to_dict()

        replica_location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.replica_location, Unset):
            replica_location = self.replica_location.to_dict()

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
                "cdpReplicaType": cdp_replica_type,
            }
        )
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if policy_unique_id is not UNSET:
            field_dict["policyUniqueId"] = policy_unique_id
        if platform_id is not UNSET:
            field_dict["platformId"] = platform_id
        if last_point_creation_time is not UNSET:
            field_dict["lastPointCreationTime"] = last_point_creation_time
        if failover_restriction_type is not UNSET:
            field_dict["failoverRestrictionType"] = failover_restriction_type
        if original_location is not UNSET:
            field_dict["originalLocation"] = original_location
        if replica_location is not UNSET:
            field_dict["replicaLocation"] = replica_location

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        type_ = EReplicaType(d.pop("type"))

        name = d.pop("name")

        platform_name = EPlatformType(d.pop("platformName"))

        creation_time = datetime.datetime.fromisoformat(d.pop("creationTime"))

        state = EReplicaState(d.pop("state"))

        restore_points_count = d.pop("restorePointsCount")

        replica_size_bytes = d.pop("replicaSizeBytes")

        cdp_replica_type = ECdpReplicaType(d.pop("cdpReplicaType"))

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

        _last_point_creation_time = d.pop("lastPointCreationTime", UNSET)
        last_point_creation_time: datetime.datetime | Unset
        if isinstance(_last_point_creation_time, Unset):
            last_point_creation_time = UNSET
        else:
            last_point_creation_time = datetime.datetime.fromisoformat(
                _last_point_creation_time
            )

        _failover_restriction_type = d.pop("failoverRestrictionType", UNSET)
        failover_restriction_type: ECdpFailoverRestrictionType | Unset
        if isinstance(_failover_restriction_type, Unset):
            failover_restriction_type = UNSET
        else:
            failover_restriction_type = ECdpFailoverRestrictionType(
                _failover_restriction_type
            )

        _original_location = d.pop("originalLocation", UNSET)
        original_location: InventoryObjectModel | Unset
        if isinstance(_original_location, Unset):
            original_location = UNSET
        else:
            original_location = InventoryObjectModel.from_dict(_original_location)

        _replica_location = d.pop("replicaLocation", UNSET)
        replica_location: InventoryObjectModel | Unset
        if isinstance(_replica_location, Unset):
            replica_location = UNSET
        else:
            replica_location = InventoryObjectModel.from_dict(_replica_location)

        cdp_replica_model = cls(
            id=id,
            type_=type_,
            name=name,
            platform_name=platform_name,
            creation_time=creation_time,
            state=state,
            restore_points_count=restore_points_count,
            replica_size_bytes=replica_size_bytes,
            cdp_replica_type=cdp_replica_type,
            job_id=job_id,
            policy_unique_id=policy_unique_id,
            platform_id=platform_id,
            last_point_creation_time=last_point_creation_time,
            failover_restriction_type=failover_restriction_type,
            original_location=original_location,
            replica_location=replica_location,
        )

        cdp_replica_model.additional_properties = d
        return cdp_replica_model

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
