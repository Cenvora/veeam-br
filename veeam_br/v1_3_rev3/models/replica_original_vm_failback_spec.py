from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_replica_failback_type import EReplicaFailbackType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.replica_failback_mode_spec import ReplicaFailbackModeSpec


T = TypeVar("T", bound="ReplicaOriginalVMFailbackSpec")


@_attrs_define
class ReplicaOriginalVMFailbackSpec:
    """Settings for failback of replicas to the original VM restored in a different location. To get inventory objects, run
    the [Get Inventory Objects](Inventory-Browser#operation/GetInventoryObjects) request.

        Attributes:
            type_ (EReplicaFailbackType): Failback type.

                | Enum Value | Description |
                |---|---|
                | OriginalLocation | Failback to the original VM that resides in the original location. |
                | OriginalVM | Failback to the original VM that was restored to a different location. |
                | Customized | Failback to a custom location. |
            destination_vm (InventoryObjectModel | Unset): Inventory object properties.
            failback_mode (ReplicaFailbackModeSpec | Unset): Failback mode.
    """

    type_: EReplicaFailbackType
    destination_vm: InventoryObjectModel | Unset = UNSET
    failback_mode: ReplicaFailbackModeSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        destination_vm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination_vm, Unset):
            destination_vm = self.destination_vm.to_dict()

        failback_mode: dict[str, Any] | Unset = UNSET
        if not isinstance(self.failback_mode, Unset):
            failback_mode = self.failback_mode.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if destination_vm is not UNSET:
            field_dict["destinationVM"] = destination_vm
        if failback_mode is not UNSET:
            field_dict["failbackMode"] = failback_mode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.replica_failback_mode_spec import ReplicaFailbackModeSpec

        d = dict(src_dict)
        type_ = EReplicaFailbackType(d.pop("type"))

        _destination_vm = d.pop("destinationVM", UNSET)
        destination_vm: InventoryObjectModel | Unset
        if isinstance(_destination_vm, Unset):
            destination_vm = UNSET
        else:
            destination_vm = InventoryObjectModel.from_dict(_destination_vm)

        _failback_mode = d.pop("failbackMode", UNSET)
        failback_mode: ReplicaFailbackModeSpec | Unset
        if isinstance(_failback_mode, Unset):
            failback_mode = UNSET
        else:
            failback_mode = ReplicaFailbackModeSpec.from_dict(_failback_mode)

        replica_original_vm_failback_spec = cls(
            type_=type_,
            destination_vm=destination_vm,
            failback_mode=failback_mode,
        )

        replica_original_vm_failback_spec.additional_properties = d
        return replica_original_vm_failback_spec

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
