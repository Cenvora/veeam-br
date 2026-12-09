from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.object_restore_point_network_info_model import (
        ObjectRestorePointNetworkInfoModel,
    )


T = TypeVar("T", bound="HvRestoreSourceNetworkAdapterModel")


@_attrs_define
class HvRestoreSourceNetworkAdapterModel:
    """Source network adapter of a cross-platform restore to Microsoft Hyper-V. The adapter is identified by the network
    interface recorded in the restore point, so you can remap each adapter separately.

        Attributes:
            network (ObjectRestorePointNetworkInfoModel): Details on backup object network interfaces.
            disconnect (bool): If `true`, the source network adapter will not be connected to any virtual network.
    """

    network: ObjectRestorePointNetworkInfoModel
    disconnect: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network = self.network.to_dict()

        disconnect = self.disconnect

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network": network,
                "disconnect": disconnect,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_restore_point_network_info_model import (
            ObjectRestorePointNetworkInfoModel,
        )

        d = dict(src_dict)
        network = ObjectRestorePointNetworkInfoModel.from_dict(d.pop("network"))

        disconnect = d.pop("disconnect")

        hv_restore_source_network_adapter_model = cls(
            network=network,
            disconnect=disconnect,
        )

        hv_restore_source_network_adapter_model.additional_properties = d
        return hv_restore_source_network_adapter_model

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
