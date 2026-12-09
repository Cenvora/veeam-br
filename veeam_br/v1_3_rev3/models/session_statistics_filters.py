from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_throughput_window import EThroughputWindow
from ..types import UNSET, Unset

T = TypeVar("T", bound="SessionStatisticsFilters")


@_attrs_define
class SessionStatisticsFilters:
    """Filters for session statistics.

    Attributes:
        throughput_window (EThroughputWindow | Unset): Time window of the throughput series.

            | Enum Value | Description |
            |---|---|
            | EntireSession | Entire current session run, with coarse-grained time buckets. |
            | Last5Minutes | Last 5 minutes, with fine-grained time buckets. |
    """

    throughput_window: EThroughputWindow | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        throughput_window: str | Unset = UNSET
        if not isinstance(self.throughput_window, Unset):
            throughput_window = self.throughput_window.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if throughput_window is not UNSET:
            field_dict["throughputWindow"] = throughput_window

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _throughput_window = d.pop("throughputWindow", UNSET)
        throughput_window: EThroughputWindow | Unset
        if isinstance(_throughput_window, Unset):
            throughput_window = UNSET
        else:
            throughput_window = EThroughputWindow(_throughput_window)

        session_statistics_filters = cls(
            throughput_window=throughput_window,
        )

        session_statistics_filters.additional_properties = d
        return session_statistics_filters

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
