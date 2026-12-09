from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateStorageSnapshotSpec")


@_attrs_define
class CreateStorageSnapshotSpec:
    """Storage snapshot settings.

    Attributes:
        volume_id (UUID): ID of the storage volume for which Veeam Backup & Replication creates the snapshot. To get the
            ID, run the [Get All Storage Volumes](Storage-Volumes#operation/GetAllStorageVolumes) request.
        name (str | Unset): Storage snapshot name. If you do not specify the name, Veeam Backup & Replication uses a
            name in the `{volumeName}_SS_{N+1}` format.
        description (str | Unset): Storage snapshot description.
    """

    volume_id: UUID
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        volume_id = str(self.volume_id)

        name = self.name

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "volumeId": volume_id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        volume_id = UUID(d.pop("volumeId"))

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        create_storage_snapshot_spec = cls(
            volume_id=volume_id,
            name=name,
            description=description,
        )

        create_storage_snapshot_spec.additional_properties = d
        return create_storage_snapshot_spec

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
