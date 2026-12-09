from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.worker_proxy_network_adapter_model import (
        WorkerProxyNetworkAdapterModel,
    )


T = TypeVar("T", bound="WorkerProxyNetworkSettingsModel")


@_attrs_define
class WorkerProxyNetworkSettingsModel:
    """Worker network settings.

    Attributes:
        networks (list[WorkerProxyNetworkAdapterModel]): Array of the worker network interface (vNIC) settings.
        obtain_dns_automatically (bool | Unset): If `true`, the worker automatically obtains DNS server IP addresses
            from a DHCP server. Default: True.
        dns_servers (list[str] | Unset): Array of IP addresses of DNS servers that the worker uses.
    """

    networks: list[WorkerProxyNetworkAdapterModel]
    obtain_dns_automatically: bool | Unset = True
    dns_servers: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        networks = []
        for networks_item_data in self.networks:
            networks_item = networks_item_data.to_dict()
            networks.append(networks_item)

        obtain_dns_automatically = self.obtain_dns_automatically

        dns_servers: list[str] | Unset = UNSET
        if not isinstance(self.dns_servers, Unset):
            dns_servers = self.dns_servers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "networks": networks,
            }
        )
        if obtain_dns_automatically is not UNSET:
            field_dict["obtainDnsAutomatically"] = obtain_dns_automatically
        if dns_servers is not UNSET:
            field_dict["dnsServers"] = dns_servers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.worker_proxy_network_adapter_model import (
            WorkerProxyNetworkAdapterModel,
        )

        d = dict(src_dict)
        networks = []
        _networks = d.pop("networks")
        for networks_item_data in _networks:
            networks_item = WorkerProxyNetworkAdapterModel.from_dict(networks_item_data)

            networks.append(networks_item)

        obtain_dns_automatically = d.pop("obtainDnsAutomatically", UNSET)

        dns_servers = cast(list[str], d.pop("dnsServers", UNSET))

        worker_proxy_network_settings_model = cls(
            networks=networks,
            obtain_dns_automatically=obtain_dns_automatically,
            dns_servers=dns_servers,
        )

        worker_proxy_network_settings_model.additional_properties = d
        return worker_proxy_network_settings_model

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
