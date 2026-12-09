from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.ecdp_restore_point_failover_type import ECDPRestorePointFailoverType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpRestorePointFailoverModel")


@_attrs_define
class CdpRestorePointFailoverModel:
    """Restore point of a CDP replica to fail over to. For the `LatestCrashConsistent` and `LatestAppConsistent` types, do
    not specify `longTermRestorePointId` or `toPointInTime`. For the `Custom` type, specify exactly one of these
    properties.

        Attributes:
            replica_id (UUID): ID of the CDP replica. To get the ID, run the [Get All
                Replicas](Replicas#operation/GetAllReplicas) request.
            type_ (ECDPRestorePointFailoverType): Type of the CDP restore point to fail over to.

                | Enum Value | Description |
                |---|---|
                | LatestCrashConsistent | Latest crash-consistent restore point. |
                | LatestAppConsistent | Latest application-consistent restore point. |
                | Custom | Restore point specified in the `longTermRestorePointId` or `toPointInTime` property. |
            long_term_restore_point_id (UUID | Unset): ID of the long-term restore point to fail over to. To get the ID, run
                the [Get All Replica Restore Points](Replicas#operation/GetObjectReplicaRestorePoints) request.
            to_point_in_time (datetime.datetime | Unset): Point in time to fail over to.
    """

    replica_id: UUID
    type_: ECDPRestorePointFailoverType
    long_term_restore_point_id: UUID | Unset = UNSET
    to_point_in_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        replica_id = str(self.replica_id)

        type_ = self.type_.value

        long_term_restore_point_id: str | Unset = UNSET
        if not isinstance(self.long_term_restore_point_id, Unset):
            long_term_restore_point_id = str(self.long_term_restore_point_id)

        to_point_in_time: str | Unset = UNSET
        if not isinstance(self.to_point_in_time, Unset):
            to_point_in_time = self.to_point_in_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "replicaId": replica_id,
                "type": type_,
            }
        )
        if long_term_restore_point_id is not UNSET:
            field_dict["longTermRestorePointId"] = long_term_restore_point_id
        if to_point_in_time is not UNSET:
            field_dict["toPointInTime"] = to_point_in_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        replica_id = UUID(d.pop("replicaId"))

        type_ = ECDPRestorePointFailoverType(d.pop("type"))

        _long_term_restore_point_id = d.pop("longTermRestorePointId", UNSET)
        long_term_restore_point_id: UUID | Unset
        if isinstance(_long_term_restore_point_id, Unset):
            long_term_restore_point_id = UNSET
        else:
            long_term_restore_point_id = UUID(_long_term_restore_point_id)

        _to_point_in_time = d.pop("toPointInTime", UNSET)
        to_point_in_time: datetime.datetime | Unset
        if isinstance(_to_point_in_time, Unset):
            to_point_in_time = UNSET
        else:
            to_point_in_time = isoparse(_to_point_in_time)

        cdp_restore_point_failover_model = cls(
            replica_id=replica_id,
            type_=type_,
            long_term_restore_point_id=long_term_restore_point_id,
            to_point_in_time=to_point_in_time,
        )

        cdp_restore_point_failover_model.additional_properties = d
        return cdp_restore_point_failover_model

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
