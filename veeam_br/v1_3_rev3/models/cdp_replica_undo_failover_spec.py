from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpReplicaUndoFailoverSpec")


@_attrs_define
class CdpReplicaUndoFailoverSpec:
    """Settings for undo failover of CDP replicas.

    Attributes:
        replica_ids (list[UUID]): Array of CDP replica IDs. To get the IDs, run the [Get All
            Replicas](Replicas#operation/GetAllReplicas) request.
        force (bool | Unset): If `true`, the undo failover operation is forced. Default: False.
        reason (str | Unset): Reason for the undo failover operation.
    """

    replica_ids: list[UUID]
    force: bool | Unset = False
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        replica_ids = []
        for replica_ids_item_data in self.replica_ids:
            replica_ids_item = str(replica_ids_item_data)
            replica_ids.append(replica_ids_item)

        force = self.force

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "replicaIds": replica_ids,
            }
        )
        if force is not UNSET:
            field_dict["force"] = force
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        replica_ids = []
        _replica_ids = d.pop("replicaIds")
        for replica_ids_item_data in _replica_ids:
            replica_ids_item = UUID(replica_ids_item_data)

            replica_ids.append(replica_ids_item)

        force = d.pop("force", UNSET)

        reason = d.pop("reason", UNSET)

        cdp_replica_undo_failover_spec = cls(
            replica_ids=replica_ids,
            force=force,
            reason=reason,
        )

        cdp_replica_undo_failover_spec.additional_properties = d
        return cdp_replica_undo_failover_spec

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
