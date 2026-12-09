from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.red_hat_open_stack_object_model import RedHatOpenStackObjectModel


T = TypeVar("T", bound="RedHatOpenStackRestoreTargetNetworkMappingModel")


@_attrs_define
class RedHatOpenStackRestoreTargetNetworkMappingModel:
    """Network mapping rule.

    - `network` must be an object of the `Network` type. The network adapter is connected to this network.
    - `floatingIpNetwork` must be an object of the `Network` type that represents an external network. A floating IP
    address for the network adapter is allocated from this network. If not specified, no floating IP address is
    allocated.

        Attributes:
            original_mac_address (str): MAC address of the source VM network adapter.
            network (RedHatOpenStackObjectModel): Red Hat OpenStack object.
            security_groups (list[RedHatOpenStackObjectModel] | Unset): Target security groups to assign to the network
                adapter. Each item must be an inventory object of the `SecurityGroup` type. If not specified, OpenStack assigns
                the default security group of the target project.
            floating_ip_network (RedHatOpenStackObjectModel | Unset): Red Hat OpenStack object.
            floating_ip (str | Unset): Floating IP address to allocate from the network specified by `floatingIpNetwork`. If
                you do not specify the address, Veeam Backup & Replication allocates an available IP address automatically. You
                can specify this property only together with `floatingIpNetwork`.
    """

    original_mac_address: str
    network: RedHatOpenStackObjectModel
    security_groups: list[RedHatOpenStackObjectModel] | Unset = UNSET
    floating_ip_network: RedHatOpenStackObjectModel | Unset = UNSET
    floating_ip: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        original_mac_address = self.original_mac_address

        network = self.network.to_dict()

        security_groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.security_groups, Unset):
            security_groups = []
            for security_groups_item_data in self.security_groups:
                security_groups_item = security_groups_item_data.to_dict()
                security_groups.append(security_groups_item)

        floating_ip_network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.floating_ip_network, Unset):
            floating_ip_network = self.floating_ip_network.to_dict()

        floating_ip = self.floating_ip

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "originalMacAddress": original_mac_address,
                "network": network,
            }
        )
        if security_groups is not UNSET:
            field_dict["securityGroups"] = security_groups
        if floating_ip_network is not UNSET:
            field_dict["floatingIpNetwork"] = floating_ip_network
        if floating_ip is not UNSET:
            field_dict["floatingIp"] = floating_ip

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.red_hat_open_stack_object_model import RedHatOpenStackObjectModel

        d = dict(src_dict)
        original_mac_address = d.pop("originalMacAddress")

        network = RedHatOpenStackObjectModel.from_dict(d.pop("network"))

        _security_groups = d.pop("securityGroups", UNSET)
        security_groups: list[RedHatOpenStackObjectModel] | Unset = UNSET
        if _security_groups is not UNSET:
            security_groups = []
            for security_groups_item_data in _security_groups:
                security_groups_item = RedHatOpenStackObjectModel.from_dict(
                    security_groups_item_data
                )

                security_groups.append(security_groups_item)

        _floating_ip_network = d.pop("floatingIpNetwork", UNSET)
        floating_ip_network: RedHatOpenStackObjectModel | Unset
        if isinstance(_floating_ip_network, Unset):
            floating_ip_network = UNSET
        else:
            floating_ip_network = RedHatOpenStackObjectModel.from_dict(
                _floating_ip_network
            )

        floating_ip = d.pop("floatingIp", UNSET)

        red_hat_open_stack_restore_target_network_mapping_model = cls(
            original_mac_address=original_mac_address,
            network=network,
            security_groups=security_groups,
            floating_ip_network=floating_ip_network,
            floating_ip=floating_ip,
        )

        red_hat_open_stack_restore_target_network_mapping_model.additional_properties = d
        return red_hat_open_stack_restore_target_network_mapping_model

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
