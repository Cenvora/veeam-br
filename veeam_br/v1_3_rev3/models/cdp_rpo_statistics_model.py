from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpRpoStatisticsModel")


@_attrs_define
class CdpRpoStatisticsModel:
    """RPO compliance statistics of CDP sync sessions.

    Attributes:
        sla_percent (int | None | Unset): Percentage of sync sessions that completed within the configured RPO period
            (SLA compliance) over the long-term reporting period.
        period_sec (int | None | Unset): Configured RPO period, in seconds.
        max_delay_ms (int | None | Unset): Maximum delay beyond the configured RPO period detected over the long-term
            reporting period, in milliseconds. The delay is calculated from the longest sync session lifetime and the
            longest continuous data transfer.
    """

    sla_percent: int | None | Unset = UNSET
    period_sec: int | None | Unset = UNSET
    max_delay_ms: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sla_percent: int | None | Unset
        if isinstance(self.sla_percent, Unset):
            sla_percent = UNSET
        else:
            sla_percent = self.sla_percent

        period_sec: int | None | Unset
        if isinstance(self.period_sec, Unset):
            period_sec = UNSET
        else:
            period_sec = self.period_sec

        max_delay_ms: int | None | Unset
        if isinstance(self.max_delay_ms, Unset):
            max_delay_ms = UNSET
        else:
            max_delay_ms = self.max_delay_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sla_percent is not UNSET:
            field_dict["slaPercent"] = sla_percent
        if period_sec is not UNSET:
            field_dict["periodSec"] = period_sec
        if max_delay_ms is not UNSET:
            field_dict["maxDelayMs"] = max_delay_ms

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_sla_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sla_percent = _parse_sla_percent(d.pop("slaPercent", UNSET))

        def _parse_period_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        period_sec = _parse_period_sec(d.pop("periodSec", UNSET))

        def _parse_max_delay_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_delay_ms = _parse_max_delay_ms(d.pop("maxDelayMs", UNSET))

        cdp_rpo_statistics_model = cls(
            sla_percent=sla_percent,
            period_sec=period_sec,
            max_delay_ms=max_delay_ms,
        )

        cdp_rpo_statistics_model.additional_properties = d
        return cdp_rpo_statistics_model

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
