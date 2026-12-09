from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hv_restore_source_network_adapter_model import (
        HvRestoreSourceNetworkAdapterModel,
    )
    from ..models.hyper_v_object_model import HyperVObjectModel


T = TypeVar("T", bound="HvRestoreTargetNetworkAdapterMappingModel")


@_attrs_define
class HvRestoreTargetNetworkAdapterMappingModel:
    """Network mapping rule for a single source network adapter. The rule is used for cross-platform Instant Recovery to
    Microsoft Hyper-V.

        Attributes:
            source_network_adapter (HvRestoreSourceNetworkAdapterModel): Source network adapter of a cross-platform restore
                to Microsoft Hyper-V. The adapter is identified by the network interface recorded in the restore point, so you
                can remap each adapter separately.
            target_network (HyperVObjectModel | Unset): Microsoft Hyper-V object.
    """

    source_network_adapter: HvRestoreSourceNetworkAdapterModel
    target_network: HyperVObjectModel | Unset = UNSET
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
        from ..models.hv_restore_source_network_adapter_model import (
            HvRestoreSourceNetworkAdapterModel,
        )
        from ..models.hyper_v_object_model import HyperVObjectModel

        d = dict(src_dict)
        source_network_adapter = HvRestoreSourceNetworkAdapterModel.from_dict(
            d.pop("sourceNetworkAdapter")
        )

        _target_network = d.pop("targetNetwork", UNSET)
        target_network: HyperVObjectModel | Unset
        if isinstance(_target_network, Unset):
            target_network = UNSET
        else:
            target_network = HyperVObjectModel.from_dict(_target_network)

        hv_restore_target_network_adapter_mapping_model = cls(
            source_network_adapter=source_network_adapter,
            target_network=target_network,
        )

        hv_restore_target_network_adapter_mapping_model.additional_properties = d
        return hv_restore_target_network_adapter_mapping_model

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
