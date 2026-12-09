from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cdp_io_filter_action import ECdpIoFilterAction

T = TypeVar("T", bound="CdpIoFilterManageClusterSpec")


@_attrs_define
class CdpIoFilterManageClusterSpec:
    """Action to perform on the CDP I/O filter of a cluster.

    Attributes:
        cluster_ref (str): VMware vSphere managed object reference ID of the cluster. To get the ID, run the [Get CDP
            I/O Filter Status for Clusters](Managed-Servers#operation/GetCdpIoFilters) request. Example: domain-c7.
        action (ECdpIoFilterAction): Allowed CDP I/O filter action.

            | Enum Value | Description |
            |---|---|
            | Install | Install the filter. If the filter is installed but out of date, the action upgrades the filter. |
            | Uninstall | Uninstall the filter. |
            | ClaimOwnership | Update the filter and transfer filter ownership to this backup server. The response contains
            this action instead of `Install` if another backup server manages the filter. |
    """

    cluster_ref: str
    action: ECdpIoFilterAction
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_ref = self.cluster_ref

        action = self.action.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "clusterRef": cluster_ref,
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_ref = d.pop("clusterRef")

        action = ECdpIoFilterAction(d.pop("action"))

        cdp_io_filter_manage_cluster_spec = cls(
            cluster_ref=cluster_ref,
            action=action,
        )

        cdp_io_filter_manage_cluster_spec.additional_properties = d
        return cdp_io_filter_manage_cluster_spec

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
