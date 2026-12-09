from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_session_bottleneck_type import ESessionBottleneckType

if TYPE_CHECKING:
    from ..models.cdp_bottleneck_busy_percent_model import CdpBottleneckBusyPercentModel


T = TypeVar("T", bound="CdpBottleneckStatisticsModel")


@_attrs_define
class CdpBottleneckStatisticsModel:
    """Bottleneck statistics of CDP data processing stages. `current` is the busiest stage at the moment the statistics
    were last updated. `mostFrequent` is the stage that was detected as the bottleneck most often over the long-term
    reporting period.

        Attributes:
            current (ESessionBottleneckType): Session bottleneck type.
            most_frequent (ESessionBottleneckType): Session bottleneck type.
            busy_percent (CdpBottleneckBusyPercentModel): Busy percentage of each CDP data processing stage at the moment
                the statistics were last updated.
    """

    current: ESessionBottleneckType
    most_frequent: ESessionBottleneckType
    busy_percent: CdpBottleneckBusyPercentModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        current = self.current.value

        most_frequent = self.most_frequent.value

        busy_percent = self.busy_percent.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "current": current,
                "mostFrequent": most_frequent,
                "busyPercent": busy_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_bottleneck_busy_percent_model import (
            CdpBottleneckBusyPercentModel,
        )

        d = dict(src_dict)
        current = ESessionBottleneckType(d.pop("current"))

        most_frequent = ESessionBottleneckType(d.pop("mostFrequent"))

        busy_percent = CdpBottleneckBusyPercentModel.from_dict(d.pop("busyPercent"))

        cdp_bottleneck_statistics_model = cls(
            current=current,
            most_frequent=most_frequent,
            busy_percent=busy_percent,
        )

        cdp_bottleneck_statistics_model.additional_properties = d
        return cdp_bottleneck_statistics_model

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
