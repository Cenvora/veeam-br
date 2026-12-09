from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_snapshot_retention_type import ESnapshotRetentionType
from ..types import UNSET, Unset

T = TypeVar("T", bound="SnapshotRetentionModel")


@_attrs_define
class SnapshotRetentionModel:
    """Snapshot retention policy.

    Attributes:
        count (int): Number of snapshots to retain or number of days to retain snapshots, depending on `type`.
        type_ (ESnapshotRetentionType | Unset): Snapshot retention type.
    """

    count: int
    type_: ESnapshotRetentionType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        count = d.pop("count")

        _type_ = d.pop("type", UNSET)
        type_: ESnapshotRetentionType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = ESnapshotRetentionType(_type_)

        snapshot_retention_model = cls(
            count=count,
            type_=type_,
        )

        snapshot_retention_model.additional_properties = d
        return snapshot_retention_model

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
