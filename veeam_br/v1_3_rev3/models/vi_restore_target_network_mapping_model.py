from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vi_restore_source_network_model import ViRestoreSourceNetworkModel
    from ..models.vmware_object_model import VmwareObjectModel


T = TypeVar("T", bound="ViRestoreTargetNetworkMappingModel")


@_attrs_define
class ViRestoreTargetNetworkMappingModel:
    """Network mapping rule.

    Attributes:
        source_network (ViRestoreSourceNetworkModel): Source network of a same-platform VMware vSphere restore,
            identified by the network name recorded in the restore point. The rule remaps every network adapter connected to
            this network.
        target_network (VmwareObjectModel | Unset): VMware vSphere object.
    """

    source_network: ViRestoreSourceNetworkModel
    target_network: VmwareObjectModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_network = self.source_network.to_dict()

        target_network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target_network, Unset):
            target_network = self.target_network.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sourceNetwork": source_network,
            }
        )
        if target_network is not UNSET:
            field_dict["targetNetwork"] = target_network

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.vi_restore_source_network_model import ViRestoreSourceNetworkModel
        from ..models.vmware_object_model import VmwareObjectModel

        d = dict(src_dict)
        source_network = ViRestoreSourceNetworkModel.from_dict(d.pop("sourceNetwork"))

        _target_network = d.pop("targetNetwork", UNSET)
        target_network: VmwareObjectModel | Unset
        if isinstance(_target_network, Unset):
            target_network = UNSET
        else:
            target_network = VmwareObjectModel.from_dict(_target_network)

        vi_restore_target_network_mapping_model = cls(
            source_network=source_network,
            target_network=target_network,
        )

        vi_restore_target_network_mapping_model.additional_properties = d
        return vi_restore_target_network_mapping_model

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
