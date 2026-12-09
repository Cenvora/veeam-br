from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_universal_cdp_network_mapping_source_type import (
    EUniversalCdpNetworkMappingSourceType,
)

if TYPE_CHECKING:
    from ..models.agent_object_model import AgentObjectModel


T = TypeVar("T", bound="DiscoveredComputerUniversalCdpNetworkMappingSourceModel")


@_attrs_define
class DiscoveredComputerUniversalCdpNetworkMappingSourceModel:
    """Network mapping source that targets every network of a specific discovered computer.

    Attributes:
        type_ (EUniversalCdpNetworkMappingSourceType): Type of a Universal CDP network mapping source.
        machine (AgentObjectModel): Agent-managed object.
    """

    type_: EUniversalCdpNetworkMappingSourceType
    machine: AgentObjectModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        machine = self.machine.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "machine": machine,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agent_object_model import AgentObjectModel

        d = dict(src_dict)
        type_ = EUniversalCdpNetworkMappingSourceType(d.pop("type"))

        machine = AgentObjectModel.from_dict(d.pop("machine"))

        discovered_computer_universal_cdp_network_mapping_source_model = cls(
            type_=type_,
            machine=machine,
        )

        discovered_computer_universal_cdp_network_mapping_source_model.additional_properties = d
        return discovered_computer_universal_cdp_network_mapping_source_model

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
