from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel


T = TypeVar("T", bound="CdpReplicaFailbackTargetVMSpec")


@_attrs_define
class CdpReplicaFailbackTargetVMSpec:
    """Target VM settings.

    Attributes:
        replica_id (UUID | Unset): CDP replica ID.
        destination_vm (InventoryObjectModel | Unset): Inventory object properties.
    """

    replica_id: UUID | Unset = UNSET
    destination_vm: InventoryObjectModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        replica_id: str | Unset = UNSET
        if not isinstance(self.replica_id, Unset):
            replica_id = str(self.replica_id)

        destination_vm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination_vm, Unset):
            destination_vm = self.destination_vm.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if replica_id is not UNSET:
            field_dict["replicaId"] = replica_id
        if destination_vm is not UNSET:
            field_dict["destinationVM"] = destination_vm

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel

        d = dict(src_dict)
        _replica_id = d.pop("replicaId", UNSET)
        replica_id: UUID | Unset
        if isinstance(_replica_id, Unset):
            replica_id = UNSET
        else:
            replica_id = UUID(_replica_id)

        _destination_vm = d.pop("destinationVM", UNSET)
        destination_vm: InventoryObjectModel | Unset
        if isinstance(_destination_vm, Unset):
            destination_vm = UNSET
        else:
            destination_vm = InventoryObjectModel.from_dict(_destination_vm)

        cdp_replica_failback_target_vm_spec = cls(
            replica_id=replica_id,
            destination_vm=destination_vm,
        )

        cdp_replica_failback_target_vm_spec.additional_properties = d
        return cdp_replica_failback_target_vm_spec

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
