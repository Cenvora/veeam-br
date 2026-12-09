from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeleteStorageSnapshotsSpec")


@_attrs_define
class DeleteStorageSnapshotsSpec:
    """Settings for deleting snapshots of a storage volume.

    Attributes:
        snapshot_ids (list[UUID]): Array of IDs of the storage snapshots to delete. All snapshots must belong to the
            storage volume specified in the path. To get the IDs, run the [Get All Storage Snapshots](Storage-
            Snapshots#operation/GetAllStorageSnapshots) request.
    """

    snapshot_ids: list[UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        snapshot_ids = []
        for snapshot_ids_item_data in self.snapshot_ids:
            snapshot_ids_item = str(snapshot_ids_item_data)
            snapshot_ids.append(snapshot_ids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "snapshotIds": snapshot_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        snapshot_ids = []
        _snapshot_ids = d.pop("snapshotIds")
        for snapshot_ids_item_data in _snapshot_ids:
            snapshot_ids_item = UUID(snapshot_ids_item_data)

            snapshot_ids.append(snapshot_ids_item)

        delete_storage_snapshots_spec = cls(
            snapshot_ids=snapshot_ids,
        )

        delete_storage_snapshots_spec.additional_properties = d
        return delete_storage_snapshots_spec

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
