from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cdp_restore_point_failover_model import CdpRestorePointFailoverModel


T = TypeVar("T", bound="CdpReplicaFailoverSpec")


@_attrs_define
class CdpReplicaFailoverSpec:
    """Failover settings for CDP replicas.

    Attributes:
        restore_points (list[CdpRestorePointFailoverModel]): Array of CDP replica restore points to fail over to.
        reason (str | Unset): Reason for the failover operation.
    """

    restore_points: list[CdpRestorePointFailoverModel]
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_points = []
        for restore_points_item_data in self.restore_points:
            restore_points_item = restore_points_item_data.to_dict()
            restore_points.append(restore_points_item)

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restorePoints": restore_points,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_restore_point_failover_model import (
            CdpRestorePointFailoverModel,
        )

        d = dict(src_dict)
        restore_points = []
        _restore_points = d.pop("restorePoints")
        for restore_points_item_data in _restore_points:
            restore_points_item = CdpRestorePointFailoverModel.from_dict(
                restore_points_item_data
            )

            restore_points.append(restore_points_item)

        reason = d.pop("reason", UNSET)

        cdp_replica_failover_spec = cls(
            restore_points=restore_points,
            reason=reason,
        )

        cdp_replica_failover_spec.additional_properties = d
        return cdp_replica_failover_spec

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
