from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ShortTermIntervalModel")


@_attrs_define
class ShortTermIntervalModel:
    """CDP short-term restore interval.

    Attributes:
        from_ (datetime.datetime): Start date and time of the restore interval.
        to (datetime.datetime): End date and time of the restore interval.
        restore_points_timestamps (list[datetime.datetime]): Array of timestamps of the short-term restore points within
            the interval. You can select one of these restore points.
    """

    from_: datetime.datetime
    to: datetime.datetime
    restore_points_timestamps: list[datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        restore_points_timestamps = []
        for restore_points_timestamps_item_data in self.restore_points_timestamps:
            restore_points_timestamps_item = (
                restore_points_timestamps_item_data.isoformat()
            )
            restore_points_timestamps.append(restore_points_timestamps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from": from_,
                "to": to,
                "restorePointsTimestamps": restore_points_timestamps,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        to = datetime.datetime.fromisoformat(d.pop("to"))

        restore_points_timestamps = []
        _restore_points_timestamps = d.pop("restorePointsTimestamps")
        for restore_points_timestamps_item_data in _restore_points_timestamps:
            restore_points_timestamps_item = datetime.datetime.fromisoformat(
                restore_points_timestamps_item_data
            )

            restore_points_timestamps.append(restore_points_timestamps_item)

        short_term_interval_model = cls(
            from_=from_,
            to=to,
            restore_points_timestamps=restore_points_timestamps,
        )

        short_term_interval_model.additional_properties = d
        return short_term_interval_model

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
