from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.universal_cdp_network_mapping_source_model import (
        UniversalCdpNetworkMappingSourceModel,
    )


T = TypeVar("T", bound="UniversalCdpNetworkMappingRuleModel")


@_attrs_define
class UniversalCdpNetworkMappingRuleModel:
    """Universal CDP network mapping rule. A rule without `source` is the default rule: Veeam Backup & Replication applies
    it to every source network that does not match a more specific rule.

        Attributes:
            target_network (InventoryObjectModel): Inventory object properties.
            source (UniversalCdpNetworkMappingSourceModel | Unset): Source networks of a Universal CDP network mapping rule.
    """

    target_network: InventoryObjectModel
    source: UniversalCdpNetworkMappingSourceModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_network = self.target_network.to_dict()

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "targetNetwork": target_network,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.universal_cdp_network_mapping_source_model import (
            UniversalCdpNetworkMappingSourceModel,
        )

        d = dict(src_dict)
        target_network = InventoryObjectModel.from_dict(d.pop("targetNetwork"))

        _source = d.pop("source", UNSET)
        source: UniversalCdpNetworkMappingSourceModel | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = UniversalCdpNetworkMappingSourceModel.from_dict(_source)

        universal_cdp_network_mapping_rule_model = cls(
            target_network=target_network,
            source=source,
        )

        universal_cdp_network_mapping_rule_model.additional_properties = d
        return universal_cdp_network_mapping_rule_model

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
