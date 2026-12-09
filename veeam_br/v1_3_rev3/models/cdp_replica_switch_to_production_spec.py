from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CdpReplicaSwitchToProductionSpec")


@_attrs_define
class CdpReplicaSwitchToProductionSpec:
    """Settings for switchover to production for CDP replicas.

    Attributes:
        replica_ids (list[UUID]): Array of CDP replica IDs. To get the IDs, run the [Get All
            Replicas](Replicas#operation/GetAllReplicas) request.
    """

    replica_ids: list[UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        replica_ids = []
        for replica_ids_item_data in self.replica_ids:
            replica_ids_item = str(replica_ids_item_data)
            replica_ids.append(replica_ids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "replicaIds": replica_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        replica_ids = []
        _replica_ids = d.pop("replicaIds")
        for replica_ids_item_data in _replica_ids:
            replica_ids_item = UUID(replica_ids_item_data)

            replica_ids.append(replica_ids_item)

        cdp_replica_switch_to_production_spec = cls(
            replica_ids=replica_ids,
        )

        cdp_replica_switch_to_production_spec.additional_properties = d
        return cdp_replica_switch_to_production_spec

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
