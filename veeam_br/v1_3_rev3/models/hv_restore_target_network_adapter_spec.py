from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.hv_restore_target_network_adapter_mapping_model import (
        HvRestoreTargetNetworkAdapterMappingModel,
    )


T = TypeVar("T", bound="HvRestoreTargetNetworkAdapterSpec")


@_attrs_define
class HvRestoreTargetNetworkAdapterSpec:
    """Networks to which the network adapters of the recovered VM will be connected. Mapping rules are applied per source
    network adapter. To get a target network object, run the [Get Inventory Objects](Inventory-
    Browser#operation/GetInventoryObjects) request with the `Network` filter.

        Attributes:
            mappings (list[HvRestoreTargetNetworkAdapterMappingModel]): Array of network mapping rules. Each rule remaps a
                single source network adapter. A source network adapter can be specified only once.
    """

    mappings: list[HvRestoreTargetNetworkAdapterMappingModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mappings = []
        for mappings_item_data in self.mappings:
            mappings_item = mappings_item_data.to_dict()
            mappings.append(mappings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mappings": mappings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.hv_restore_target_network_adapter_mapping_model import (
            HvRestoreTargetNetworkAdapterMappingModel,
        )

        d = dict(src_dict)
        mappings = []
        _mappings = d.pop("mappings")
        for mappings_item_data in _mappings:
            mappings_item = HvRestoreTargetNetworkAdapterMappingModel.from_dict(
                mappings_item_data
            )

            mappings.append(mappings_item)

        hv_restore_target_network_adapter_spec = cls(
            mappings=mappings,
        )

        hv_restore_target_network_adapter_spec.additional_properties = d
        return hv_restore_target_network_adapter_spec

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
