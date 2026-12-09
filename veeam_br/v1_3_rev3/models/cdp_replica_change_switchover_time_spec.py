from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.replica_change_switchover_mode_spec import (
        ReplicaChangeSwitchoverModeSpec,
    )


T = TypeVar("T", bound="CdpReplicaChangeSwitchoverTimeSpec")


@_attrs_define
class CdpReplicaChangeSwitchoverTimeSpec:
    """Settings for changing switchover time for CDP replicas.

    Attributes:
        replica_ids (list[UUID]): Array of CDP replica IDs for which you want to change switchover time. To get the IDs,
            run the [Get All Replicas](Replicas#operation/GetAllReplicas) request.
        failback_mode (ReplicaChangeSwitchoverModeSpec): Switchover mode for changing switchover time.
    """

    replica_ids: list[UUID]
    failback_mode: ReplicaChangeSwitchoverModeSpec
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        replica_ids = []
        for replica_ids_item_data in self.replica_ids:
            replica_ids_item = str(replica_ids_item_data)
            replica_ids.append(replica_ids_item)

        failback_mode = self.failback_mode.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "replicaIds": replica_ids,
                "failbackMode": failback_mode,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.replica_change_switchover_mode_spec import (
            ReplicaChangeSwitchoverModeSpec,
        )

        d = dict(src_dict)
        replica_ids = []
        _replica_ids = d.pop("replicaIds")
        for replica_ids_item_data in _replica_ids:
            replica_ids_item = UUID(replica_ids_item_data)

            replica_ids.append(replica_ids_item)

        failback_mode = ReplicaChangeSwitchoverModeSpec.from_dict(d.pop("failbackMode"))

        cdp_replica_change_switchover_time_spec = cls(
            replica_ids=replica_ids,
            failback_mode=failback_mode,
        )

        cdp_replica_change_switchover_time_spec.additional_properties = d
        return cdp_replica_change_switchover_time_spec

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
