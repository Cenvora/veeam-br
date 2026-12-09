from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cdp_schedule_window_day_hours_model import (
        CdpScheduleWindowDayHoursModel,
    )


T = TypeVar("T", bound="CdpScheduleWindowModel")


@_attrs_define
class CdpScheduleWindowModel:
    """Schedule of long-term restore points for the CDP policy. The schedule defines time periods when Veeam Backup &
    Replication creates application-consistent and crash-consistent long-term restore points.

        Attributes:
            days (list[CdpScheduleWindowDayHoursModel]): Array of hourly schemes for days of the week.
    """

    days: list[CdpScheduleWindowDayHoursModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "days": days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_schedule_window_day_hours_model import (
            CdpScheduleWindowDayHoursModel,
        )

        d = dict(src_dict)
        days = []
        _days = d.pop("days")
        for days_item_data in _days:
            days_item = CdpScheduleWindowDayHoursModel.from_dict(days_item_data)

            days.append(days_item)

        cdp_schedule_window_model = cls(
            days=days,
        )

        cdp_schedule_window_model.additional_properties = d
        return cdp_schedule_window_model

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
