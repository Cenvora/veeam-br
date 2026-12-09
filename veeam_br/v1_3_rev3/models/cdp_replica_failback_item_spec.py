from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.replica_failback_settings_spec import ReplicaFailbackSettingsSpec


T = TypeVar("T", bound="CdpReplicaFailbackItemSpec")


@_attrs_define
class CdpReplicaFailbackItemSpec:
    """CDP replica and failback settings. For universal CDP replicas, the failback `type` must be `Customized`, and
    `destinationHost` is required.

        Attributes:
            replica_id (UUID): ID of the replica from which you want to fail back. To get the ID, run the [Get All
                Replicas](Replicas#operation/GetAllReplicas) request.
            settings (ReplicaFailbackSettingsSpec): Failback destination settings.
    """

    replica_id: UUID
    settings: ReplicaFailbackSettingsSpec
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        replica_id = str(self.replica_id)

        settings = self.settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "replicaId": replica_id,
                "settings": settings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.replica_failback_settings_spec import ReplicaFailbackSettingsSpec

        d = dict(src_dict)
        replica_id = UUID(d.pop("replicaId"))

        settings = ReplicaFailbackSettingsSpec.from_dict(d.pop("settings"))

        cdp_replica_failback_item_spec = cls(
            replica_id=replica_id,
            settings=settings,
        )

        cdp_replica_failback_item_spec.additional_properties = d
        return cdp_replica_failback_item_spec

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
