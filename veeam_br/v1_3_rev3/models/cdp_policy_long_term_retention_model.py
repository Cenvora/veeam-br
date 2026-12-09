from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cdp_schedule_window_model import CdpScheduleWindowModel


T = TypeVar("T", bound="CdpPolicyLongTermRetentionModel")


@_attrs_define
class CdpPolicyLongTermRetentionModel:
    """Long-term retention options for the CDP policy.

    Attributes:
        period_hours (int): Frequency of creating long-term restore points, in hours.
        keep_interval_days (int): Number of days to keep long-term restore points.
        schedule (CdpScheduleWindowModel): Schedule of long-term restore points for the CDP policy. The schedule defines
            time periods when Veeam Backup & Replication creates application-consistent and crash-consistent long-term
            restore points.
        hourly_offset (int | Unset): Start time within an hour, in minutes. Veeam Backup & Replication shifts the
            schedule of long-term restore points forward by this number of minutes.
    """

    period_hours: int
    keep_interval_days: int
    schedule: CdpScheduleWindowModel
    hourly_offset: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period_hours = self.period_hours

        keep_interval_days = self.keep_interval_days

        schedule = self.schedule.to_dict()

        hourly_offset = self.hourly_offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "periodHours": period_hours,
                "keepIntervalDays": keep_interval_days,
                "schedule": schedule,
            }
        )
        if hourly_offset is not UNSET:
            field_dict["hourlyOffset"] = hourly_offset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cdp_schedule_window_model import CdpScheduleWindowModel

        d = dict(src_dict)
        period_hours = d.pop("periodHours")

        keep_interval_days = d.pop("keepIntervalDays")

        schedule = CdpScheduleWindowModel.from_dict(d.pop("schedule"))

        hourly_offset = d.pop("hourlyOffset", UNSET)

        cdp_policy_long_term_retention_model = cls(
            period_hours=period_hours,
            keep_interval_days=keep_interval_days,
            schedule=schedule,
            hourly_offset=hourly_offset,
        )

        cdp_policy_long_term_retention_model.additional_properties = d
        return cdp_policy_long_term_retention_model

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
