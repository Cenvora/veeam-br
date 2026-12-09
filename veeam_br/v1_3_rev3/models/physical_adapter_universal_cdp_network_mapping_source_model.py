from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_universal_cdp_network_mapping_source_type import (
    EUniversalCdpNetworkMappingSourceType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PhysicalAdapterUniversalCdpNetworkMappingSourceModel")


@_attrs_define
class PhysicalAdapterUniversalCdpNetworkMappingSourceModel:
    """Network mapping source that targets a single physical network adapter, identified by its MAC address.

    Attributes:
        type_ (EUniversalCdpNetworkMappingSourceType): Type of a Universal CDP network mapping source.
        mac_address (str): MAC address of the physical network adapter, in the `AA:BB:CC:DD:EE:FF` format.
        bios_uuid (str | Unset): BIOS UUID of the discovered computer that has this physical network adapter. The
            response contains the property only if Veeam Backup & Replication can match the adapter to a discovered
            computer. Veeam Backup & Replication ignores this value in requests.
        name (str | Unset): Name of the physical network adapter. Veeam Backup & Replication ignores this value in
            requests.
    """

    type_: EUniversalCdpNetworkMappingSourceType
    mac_address: str
    bios_uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        mac_address = self.mac_address

        bios_uuid = self.bios_uuid

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "macAddress": mac_address,
            }
        )
        if bios_uuid is not UNSET:
            field_dict["biosUuid"] = bios_uuid
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = EUniversalCdpNetworkMappingSourceType(d.pop("type"))

        mac_address = d.pop("macAddress")

        bios_uuid = d.pop("biosUuid", UNSET)

        name = d.pop("name", UNSET)

        physical_adapter_universal_cdp_network_mapping_source_model = cls(
            type_=type_,
            mac_address=mac_address,
            bios_uuid=bios_uuid,
            name=name,
        )

        physical_adapter_universal_cdp_network_mapping_source_model.additional_properties = d
        return physical_adapter_universal_cdp_network_mapping_source_model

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
