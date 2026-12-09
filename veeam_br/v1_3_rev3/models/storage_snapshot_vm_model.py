from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_snapshot_vm_state import EStorageSnapshotVmState
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageSnapshotVmModel")


@_attrs_define
class StorageSnapshotVmModel:
    """VM in a storage snapshot.

    Attributes:
        id (UUID): VM object ID.
        restore_point_id (UUID): ID of the restore point that represents the VM in the storage snapshot.
        name (str): VM name.
        state (EStorageSnapshotVmState): State of the VM in the storage snapshot.
        size_bytes (int): VM size in bytes.
        host_name (str | Unset): Name of the host where the VM resided when the storage snapshot was created. The
            response does not contain the property for file share entries.
        protected_by (str | Unset): Name of the job that protects the VM in the storage snapshot. The response does not
            contain the property if the snapshot was created outside a job.
    """

    id: UUID
    restore_point_id: UUID
    name: str
    state: EStorageSnapshotVmState
    size_bytes: int
    host_name: str | Unset = UNSET
    protected_by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        restore_point_id = str(self.restore_point_id)

        name = self.name

        state = self.state.value

        size_bytes = self.size_bytes

        host_name = self.host_name

        protected_by = self.protected_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "restorePointId": restore_point_id,
                "name": name,
                "state": state,
                "sizeBytes": size_bytes,
            }
        )
        if host_name is not UNSET:
            field_dict["hostName"] = host_name
        if protected_by is not UNSET:
            field_dict["protectedBy"] = protected_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        restore_point_id = UUID(d.pop("restorePointId"))

        name = d.pop("name")

        state = EStorageSnapshotVmState(d.pop("state"))

        size_bytes = d.pop("sizeBytes")

        host_name = d.pop("hostName", UNSET)

        protected_by = d.pop("protectedBy", UNSET)

        storage_snapshot_vm_model = cls(
            id=id,
            restore_point_id=restore_point_id,
            name=name,
            state=state,
            size_bytes=size_bytes,
            host_name=host_name,
            protected_by=protected_by,
        )

        storage_snapshot_vm_model.additional_properties = d
        return storage_snapshot_vm_model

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
