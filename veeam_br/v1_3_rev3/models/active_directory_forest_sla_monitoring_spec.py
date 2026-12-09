from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_sla_mode import EActiveDirectorySlaMode

T = TypeVar("T", bound="ActiveDirectoryForestSlaMonitoringSpec")


@_attrs_define
class ActiveDirectoryForestSlaMonitoringSpec:
    """SLA compliance settings of the Active Directory forest. To specify the SLA requirements, use the `slaRequirements`
    property.

        Attributes:
            mode (EActiveDirectorySlaMode): SLA compliance mode of the Active Directory forest.

                | Enum Value | Description |
                |---|---|
                | Passive | Veeam Backup & Replication detects and reports unprotected domain controllers and does not change
                backup jobs. |
                | Active | Veeam Backup & Replication detects and reports unprotected domain controllers and adds them to the
                backup jobs that you select in `catchAllJobs.jobs`. |
    """

    mode: EActiveDirectorySlaMode
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mode": mode,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        mode = EActiveDirectorySlaMode(d.pop("mode"))

        active_directory_forest_sla_monitoring_spec = cls(
            mode=mode,
        )

        active_directory_forest_sla_monitoring_spec.additional_properties = d
        return active_directory_forest_sla_monitoring_spec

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
