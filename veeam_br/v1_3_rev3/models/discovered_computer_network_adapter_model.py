from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DiscoveredComputerNetworkAdapterModel")


@_attrs_define
class DiscoveredComputerNetworkAdapterModel:
    """Network adapter of a discovered computer. Use the returned adapter as a source when configuring network mapping
    rules for a universal CDP policy.

        Attributes:
            id (UUID): Network adapter ID.
            mac_address (str): MAC address of the network adapter in the `AA:BB:CC:DD:EE:FF` format.
            name (str | Unset): Friendly name of the network adapter.
    """

    id: UUID
    mac_address: str
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        mac_address = self.mac_address

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "macAddress": mac_address,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        mac_address = d.pop("macAddress")

        name = d.pop("name", UNSET)

        discovered_computer_network_adapter_model = cls(
            id=id,
            mac_address=mac_address,
            name=name,
        )

        discovered_computer_network_adapter_model.additional_properties = d
        return discovered_computer_network_adapter_model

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
