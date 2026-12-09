from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkerProxyNetworkAdapterModel")


@_attrs_define
class WorkerProxyNetworkAdapterModel:
    """Worker network interface (vNIC) settings.

    Attributes:
        network_id (str | Unset): ID of the network the worker is connected to. To get the ID, run the [Get Inventory
            Objects](Inventory-Browser#operation/GetInventoryObjects) request and use the `objectId` value of the `Network`
            object.
        network_name (str | Unset): Name of the network the worker is connected to.
        floating_ip_network_id (str | Unset): ID of the external network from which a floating IP address is allocated
            for the network interface. If you do not specify the network, no floating IP address is allocated. If you omit
            the property when you edit a worker, Veeam Backup & Replication removes the floating IP address. To get the ID,
            run the [Get Inventory Objects](Inventory-Browser#operation/GetInventoryObjects) request and use the `objectId`
            value of the `Network` object that represents the external network.
        security_group_ids (list[str] | Unset): Array of IDs of the security groups assigned to the network interface.
            If you do not specify the security groups or specify an empty array, Veeam Backup & Replication assigns the
            default security group of the project. To get the IDs, run the [Get Inventory Objects](Inventory-
            Browser#operation/GetInventoryObjects) request and use the `objectId` values of the `SecurityGroup` objects.
        obtain_ip_automatically (bool | Unset): If `true`, the worker automatically obtains an IP address from a DHCP
            server. Default: True.
        ip_address (str | Unset): IP address of the worker network interface.
        subnet_mask (str | Unset): Subnet mask of the worker network interface.
        default_gateway (str | Unset): Default gateway of the worker network interface.
    """

    network_id: str | Unset = UNSET
    network_name: str | Unset = UNSET
    floating_ip_network_id: str | Unset = UNSET
    security_group_ids: list[str] | Unset = UNSET
    obtain_ip_automatically: bool | Unset = True
    ip_address: str | Unset = UNSET
    subnet_mask: str | Unset = UNSET
    default_gateway: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_id = self.network_id

        network_name = self.network_name

        floating_ip_network_id = self.floating_ip_network_id

        security_group_ids: list[str] | Unset = UNSET
        if not isinstance(self.security_group_ids, Unset):
            security_group_ids = self.security_group_ids

        obtain_ip_automatically = self.obtain_ip_automatically

        ip_address = self.ip_address

        subnet_mask = self.subnet_mask

        default_gateway = self.default_gateway

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network_id is not UNSET:
            field_dict["networkId"] = network_id
        if network_name is not UNSET:
            field_dict["networkName"] = network_name
        if floating_ip_network_id is not UNSET:
            field_dict["floatingIpNetworkId"] = floating_ip_network_id
        if security_group_ids is not UNSET:
            field_dict["securityGroupIds"] = security_group_ids
        if obtain_ip_automatically is not UNSET:
            field_dict["obtainIpAutomatically"] = obtain_ip_automatically
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if subnet_mask is not UNSET:
            field_dict["subnetMask"] = subnet_mask
        if default_gateway is not UNSET:
            field_dict["defaultGateway"] = default_gateway

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_id = d.pop("networkId", UNSET)

        network_name = d.pop("networkName", UNSET)

        floating_ip_network_id = d.pop("floatingIpNetworkId", UNSET)

        security_group_ids = cast(list[str], d.pop("securityGroupIds", UNSET))

        obtain_ip_automatically = d.pop("obtainIpAutomatically", UNSET)

        ip_address = d.pop("ipAddress", UNSET)

        subnet_mask = d.pop("subnetMask", UNSET)

        default_gateway = d.pop("defaultGateway", UNSET)

        worker_proxy_network_adapter_model = cls(
            network_id=network_id,
            network_name=network_name,
            floating_ip_network_id=floating_ip_network_id,
            security_group_ids=security_group_ids,
            obtain_ip_automatically=obtain_ip_automatically,
            ip_address=ip_address,
            subnet_mask=subnet_mask,
            default_gateway=default_gateway,
        )

        worker_proxy_network_adapter_model.additional_properties = d
        return worker_proxy_network_adapter_model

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
