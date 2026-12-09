from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="HvRestoreSourceNetworkModel")


@_attrs_define
class HvRestoreSourceNetworkModel:
    """Source network of a same-platform Microsoft Hyper-V restore, identified by the name of the virtual switch of the
    source host recorded in the restore point. The rule remaps every network adapter connected to this switch.

        Attributes:
            name (str): Name of the source network as recorded in the restore point. To get the name, run the [Get Restore
                Point Network Info](Restore-Points#operation/GetObjectRestorePointNetworkInfo) request.
            disconnect (bool): If `true`, the restored VM will not be connected to any virtual network.
    """

    name: str
    disconnect: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        disconnect = self.disconnect

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "disconnect": disconnect,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        disconnect = d.pop("disconnect")

        hv_restore_source_network_model = cls(
            name=name,
            disconnect=disconnect,
        )

        hv_restore_source_network_model.additional_properties = d
        return hv_restore_source_network_model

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
