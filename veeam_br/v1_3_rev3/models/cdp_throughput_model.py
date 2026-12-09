from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cdp_throughput_point_model import CdpThroughputPointModel


T = TypeVar("T", bound="CdpThroughputModel")


@_attrs_define
class CdpThroughputModel:
    """Throughput history of the current session run. History of previous session runs is not retained. Each point covers a
    time bucket of `pointIntervalSec` seconds. To get the average speed within a bucket, divide the point value by
    `pointIntervalSec`. Buckets with no activity are omitted and must be treated as zero. While the session is running,
    the last bucket may be incomplete.

        Attributes:
            point_interval_sec (int): Width of the time bucket that each throughput point covers, in seconds. The width
                depends on the session duration and the `throughputWindow` query parameter.
            points (list[CdpThroughputPointModel]): Throughput points ordered by time.
    """

    point_interval_sec: int
    points: list[CdpThroughputPointModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        point_interval_sec = self.point_interval_sec

        points = []
        for points_item_data in self.points:
            points_item = points_item_data.to_dict()
            points.append(points_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pointIntervalSec": point_interval_sec,
                "points": points,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_throughput_point_model import CdpThroughputPointModel

        d = dict(src_dict)
        point_interval_sec = d.pop("pointIntervalSec")

        points = []
        _points = d.pop("points")
        for points_item_data in _points:
            points_item = CdpThroughputPointModel.from_dict(points_item_data)

            points.append(points_item)

        cdp_throughput_model = cls(
            point_interval_sec=point_interval_sec,
            points=points,
        )

        cdp_throughput_model.additional_properties = d
        return cdp_throughput_model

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
