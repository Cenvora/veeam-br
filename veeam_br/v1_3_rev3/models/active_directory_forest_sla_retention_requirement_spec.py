from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_forest_sla_retention_tier_spec import (
        ActiveDirectoryForestSlaRetentionTierSpec,
    )


T = TypeVar("T", bound="ActiveDirectoryForestSlaRetentionRequirementSpec")


@_attrs_define
class ActiveDirectoryForestSlaRetentionRequirementSpec:
    """Required retention for backups of domain controllers of the forest. Veeam Backup & Replication checks the daily tier
    against the short-term retention policy of the job, and the weekly, monthly and yearly tiers against the GFS
    retention policy of the job.

        Attributes:
            is_enabled (bool): If `true`, Veeam Backup & Replication checks the backup retention. If you omit the property,
                Veeam Backup & Replication treats it as `false`. If the property is `true` but no tier is enabled, Veeam Backup
                & Replication does not check the retention.
            daily (ActiveDirectoryForestSlaRetentionTierSpec | Unset): Required retention for one tier. Veeam Backup &
                Replication checks the tier only if `isEnabled` is `true`. If you disable the tier, Veeam Backup & Replication
                keeps the `backups` value.
            weekly (ActiveDirectoryForestSlaRetentionTierSpec | Unset): Required retention for one tier. Veeam Backup &
                Replication checks the tier only if `isEnabled` is `true`. If you disable the tier, Veeam Backup & Replication
                keeps the `backups` value.
            monthly (ActiveDirectoryForestSlaRetentionTierSpec | Unset): Required retention for one tier. Veeam Backup &
                Replication checks the tier only if `isEnabled` is `true`. If you disable the tier, Veeam Backup & Replication
                keeps the `backups` value.
            yearly (ActiveDirectoryForestSlaRetentionTierSpec | Unset): Required retention for one tier. Veeam Backup &
                Replication checks the tier only if `isEnabled` is `true`. If you disable the tier, Veeam Backup & Replication
                keeps the `backups` value.
    """

    is_enabled: bool
    daily: ActiveDirectoryForestSlaRetentionTierSpec | Unset = UNSET
    weekly: ActiveDirectoryForestSlaRetentionTierSpec | Unset = UNSET
    monthly: ActiveDirectoryForestSlaRetentionTierSpec | Unset = UNSET
    yearly: ActiveDirectoryForestSlaRetentionTierSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        daily: dict[str, Any] | Unset = UNSET
        if not isinstance(self.daily, Unset):
            daily = self.daily.to_dict()

        weekly: dict[str, Any] | Unset = UNSET
        if not isinstance(self.weekly, Unset):
            weekly = self.weekly.to_dict()

        monthly: dict[str, Any] | Unset = UNSET
        if not isinstance(self.monthly, Unset):
            monthly = self.monthly.to_dict()

        yearly: dict[str, Any] | Unset = UNSET
        if not isinstance(self.yearly, Unset):
            yearly = self.yearly.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
            }
        )
        if daily is not UNSET:
            field_dict["daily"] = daily
        if weekly is not UNSET:
            field_dict["weekly"] = weekly
        if monthly is not UNSET:
            field_dict["monthly"] = monthly
        if yearly is not UNSET:
            field_dict["yearly"] = yearly

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_sla_retention_tier_spec import (
            ActiveDirectoryForestSlaRetentionTierSpec,
        )

        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        _daily = d.pop("daily", UNSET)
        daily: ActiveDirectoryForestSlaRetentionTierSpec | Unset
        if isinstance(_daily, Unset):
            daily = UNSET
        else:
            daily = ActiveDirectoryForestSlaRetentionTierSpec.from_dict(_daily)

        _weekly = d.pop("weekly", UNSET)
        weekly: ActiveDirectoryForestSlaRetentionTierSpec | Unset
        if isinstance(_weekly, Unset):
            weekly = UNSET
        else:
            weekly = ActiveDirectoryForestSlaRetentionTierSpec.from_dict(_weekly)

        _monthly = d.pop("monthly", UNSET)
        monthly: ActiveDirectoryForestSlaRetentionTierSpec | Unset
        if isinstance(_monthly, Unset):
            monthly = UNSET
        else:
            monthly = ActiveDirectoryForestSlaRetentionTierSpec.from_dict(_monthly)

        _yearly = d.pop("yearly", UNSET)
        yearly: ActiveDirectoryForestSlaRetentionTierSpec | Unset
        if isinstance(_yearly, Unset):
            yearly = UNSET
        else:
            yearly = ActiveDirectoryForestSlaRetentionTierSpec.from_dict(_yearly)

        active_directory_forest_sla_retention_requirement_spec = cls(
            is_enabled=is_enabled,
            daily=daily,
            weekly=weekly,
            monthly=monthly,
            yearly=yearly,
        )

        active_directory_forest_sla_retention_requirement_spec.additional_properties = d
        return active_directory_forest_sla_retention_requirement_spec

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
