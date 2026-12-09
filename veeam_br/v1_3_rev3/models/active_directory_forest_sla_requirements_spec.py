from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_forest_sla_frequency_requirement_spec import (
        ActiveDirectoryForestSlaFrequencyRequirementSpec,
    )
    from ..models.active_directory_forest_sla_retention_requirement_spec import (
        ActiveDirectoryForestSlaRetentionRequirementSpec,
    )


T = TypeVar("T", bound="ActiveDirectoryForestSlaRequirementsSpec")


@_attrs_define
class ActiveDirectoryForestSlaRequirementsSpec:
    """SLA requirements that backup jobs protecting domain controllers of the forest must meet.

    Attributes:
        frequency (ActiveDirectoryForestSlaFrequencyRequirementSpec | Unset): Required backup frequency for jobs that
            protect domain controllers of the forest. You can specify only one interval. If `unit` is `Minutes`, `interval`
            must be from 60 to 9999. For other units, `interval` must be from 1 to 9999.
        retention (ActiveDirectoryForestSlaRetentionRequirementSpec | Unset): Required retention for backups of domain
            controllers of the forest. Veeam Backup & Replication checks the daily tier against the short-term retention
            policy of the job, and the weekly, monthly and yearly tiers against the GFS retention policy of the job.
        require_all_domain_controllers (bool | Unset): If `true`, all domain controllers in each domain must meet the
            SLA requirements. If `false`, at least one domain controller in each domain must meet the requirements. By
            default, the value is `false`. Default: False.
    """

    frequency: ActiveDirectoryForestSlaFrequencyRequirementSpec | Unset = UNSET
    retention: ActiveDirectoryForestSlaRetentionRequirementSpec | Unset = UNSET
    require_all_domain_controllers: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        frequency: dict[str, Any] | Unset = UNSET
        if not isinstance(self.frequency, Unset):
            frequency = self.frequency.to_dict()

        retention: dict[str, Any] | Unset = UNSET
        if not isinstance(self.retention, Unset):
            retention = self.retention.to_dict()

        require_all_domain_controllers = self.require_all_domain_controllers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if retention is not UNSET:
            field_dict["retention"] = retention
        if require_all_domain_controllers is not UNSET:
            field_dict["requireAllDomainControllers"] = require_all_domain_controllers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_sla_frequency_requirement_spec import (
            ActiveDirectoryForestSlaFrequencyRequirementSpec,
        )
        from ..models.active_directory_forest_sla_retention_requirement_spec import (
            ActiveDirectoryForestSlaRetentionRequirementSpec,
        )

        d = dict(src_dict)
        _frequency = d.pop("frequency", UNSET)
        frequency: ActiveDirectoryForestSlaFrequencyRequirementSpec | Unset
        if isinstance(_frequency, Unset):
            frequency = UNSET
        else:
            frequency = ActiveDirectoryForestSlaFrequencyRequirementSpec.from_dict(
                _frequency
            )

        _retention = d.pop("retention", UNSET)
        retention: ActiveDirectoryForestSlaRetentionRequirementSpec | Unset
        if isinstance(_retention, Unset):
            retention = UNSET
        else:
            retention = ActiveDirectoryForestSlaRetentionRequirementSpec.from_dict(
                _retention
            )

        require_all_domain_controllers = d.pop("requireAllDomainControllers", UNSET)

        active_directory_forest_sla_requirements_spec = cls(
            frequency=frequency,
            retention=retention,
            require_all_domain_controllers=require_all_domain_controllers,
        )

        active_directory_forest_sla_requirements_spec.additional_properties = d
        return active_directory_forest_sla_requirements_spec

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
