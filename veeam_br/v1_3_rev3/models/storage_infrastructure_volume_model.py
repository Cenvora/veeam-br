from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageInfrastructureVolumeModel")


@_attrs_define
class StorageInfrastructureVolumeModel:
    """Volume discovered on a storage system. Veeam Backup & Replication does not store the volume in the configuration
    database, so the model has no `id` property and no statistics such as `sizeBytes`, `snapshotCount` or
    `lastSnapshotAt`.

        Attributes:
            name (str): Volume name on the storage system.
            host_name (str): Name of the parent storage host.
            internal_id (str): Internal ID of the volume on the storage system.
            storage_internal_id (str | Unset): Internal ID of the storage system. The response contains the property for
                hosts with multiple storage systems, where the property qualifies `internalId`. The response does not contain
                the property if `internalId` is unique on its own, for example, for single-storage hosts or native plug-ins.
    """

    name: str
    host_name: str
    internal_id: str
    storage_internal_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        host_name = self.host_name

        internal_id = self.internal_id

        storage_internal_id = self.storage_internal_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "hostName": host_name,
                "internalId": internal_id,
            }
        )
        if storage_internal_id is not UNSET:
            field_dict["storageInternalId"] = storage_internal_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        host_name = d.pop("hostName")

        internal_id = d.pop("internalId")

        storage_internal_id = d.pop("storageInternalId", UNSET)

        storage_infrastructure_volume_model = cls(
            name=name,
            host_name=host_name,
            internal_id=internal_id,
            storage_internal_id=storage_internal_id,
        )

        storage_infrastructure_volume_model.additional_properties = d
        return storage_infrastructure_volume_model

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
