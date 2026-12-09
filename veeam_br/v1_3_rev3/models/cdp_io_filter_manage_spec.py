from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cdp_io_filter_manage_cluster_spec import CdpIoFilterManageClusterSpec


T = TypeVar("T", bound="CdpIoFilterManageSpec")


@_attrs_define
class CdpIoFilterManageSpec:
    """Settings for managing CDP I/O filters on VMware vSphere clusters.

    Attributes:
        clusters (list[CdpIoFilterManageClusterSpec]): Array of actions to perform on the CDP I/O filters of clusters.
    """

    clusters: list[CdpIoFilterManageClusterSpec]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        clusters = []
        for clusters_item_data in self.clusters:
            clusters_item = clusters_item_data.to_dict()
            clusters.append(clusters_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "clusters": clusters,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_io_filter_manage_cluster_spec import (
            CdpIoFilterManageClusterSpec,
        )

        d = dict(src_dict)
        clusters = []
        _clusters = d.pop("clusters")
        for clusters_item_data in _clusters:
            clusters_item = CdpIoFilterManageClusterSpec.from_dict(clusters_item_data)

            clusters.append(clusters_item)

        cdp_io_filter_manage_spec = cls(
            clusters=clusters,
        )

        cdp_io_filter_manage_spec.additional_properties = d
        return cdp_io_filter_manage_spec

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
