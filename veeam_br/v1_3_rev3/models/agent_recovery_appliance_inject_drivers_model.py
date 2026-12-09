from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentRecoveryApplianceInjectDriversModel")


@_attrs_define
class AgentRecoveryApplianceInjectDriversModel:
    """Driver injection settings of an agent recovery appliance.

    Attributes:
        inject_drivers (bool): If `true`, Veeam Backup & Replication injects drivers during volume restore to the agent
            recovery appliance.
    """

    inject_drivers: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        inject_drivers = self.inject_drivers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "injectDrivers": inject_drivers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        inject_drivers = d.pop("injectDrivers")

        agent_recovery_appliance_inject_drivers_model = cls(
            inject_drivers=inject_drivers,
        )

        agent_recovery_appliance_inject_drivers_model.additional_properties = d
        return agent_recovery_appliance_inject_drivers_model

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
