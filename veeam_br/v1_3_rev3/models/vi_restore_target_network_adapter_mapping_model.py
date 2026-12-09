from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.vi_restore_source_network_adapter_model import (
        ViRestoreSourceNetworkAdapterModel,
    )


T = TypeVar("T", bound="ViRestoreTargetNetworkAdapterMappingModel")


@_attrs_define
class ViRestoreTargetNetworkAdapterMappingModel:
    """Network mapping rule for a single source network adapter. The rule is used for cross-platform restores to VMware
    vSphere and for restores into a VCF Automation namespace.<p>`targetNetwork` accepts a VMware vSphere network for a
    cross-platform restore to VMware vSphere, or a VCF Automation namespace network (`platform: VcfAutomation`, `type:
    Subnet` or `SubnetSet`, as returned in the `Networks` hierarchy of the inventory) for a restore into a namespace.
    Each operation states which platforms it accepts and rejects other platforms.</p><p>If you omit `targetNetwork` and
    do not set `disconnect`, the network adapter stays unchanged: a restore to VMware vSphere keeps the network recorded
    in the restore point, and a restore into a VCF Automation namespace connects the adapter to the default network of
    the namespace.</p>

        Attributes:
            source_network_adapter (ViRestoreSourceNetworkAdapterModel): Source network adapter of a cross-platform restore
                to VMware vSphere. The adapter is identified by the network interface recorded in the restore point, so you can
                remap each adapter separately.
            target_network (InventoryObjectModel | Unset): Inventory object properties.
    """

    source_network_adapter: ViRestoreSourceNetworkAdapterModel
    target_network: InventoryObjectModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_network_adapter = self.source_network_adapter.to_dict()

        target_network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target_network, Unset):
            target_network = self.target_network.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sourceNetworkAdapter": source_network_adapter,
            }
        )
        if target_network is not UNSET:
            field_dict["targetNetwork"] = target_network

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.vi_restore_source_network_adapter_model import (
            ViRestoreSourceNetworkAdapterModel,
        )

        d = dict(src_dict)
        source_network_adapter = ViRestoreSourceNetworkAdapterModel.from_dict(
            d.pop("sourceNetworkAdapter")
        )

        _target_network = d.pop("targetNetwork", UNSET)
        target_network: InventoryObjectModel | Unset
        if isinstance(_target_network, Unset):
            target_network = UNSET
        else:
            target_network = InventoryObjectModel.from_dict(_target_network)

        vi_restore_target_network_adapter_mapping_model = cls(
            source_network_adapter=source_network_adapter,
            target_network=target_network,
        )

        vi_restore_target_network_adapter_mapping_model.additional_properties = d
        return vi_restore_target_network_adapter_mapping_model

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
