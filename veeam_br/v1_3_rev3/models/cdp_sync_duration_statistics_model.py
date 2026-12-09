from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpSyncDurationStatisticsModel")


@_attrs_define
class CdpSyncDurationStatisticsModel:
    """Duration of CDP sync sessions over the long-term reporting period.

    Attributes:
        avg_ms (int | None | Unset): Average sync session duration, in milliseconds.
        max_ms (int | None | Unset): Maximum sync session duration, in milliseconds.
    """

    avg_ms: int | None | Unset = UNSET
    max_ms: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avg_ms: int | None | Unset
        if isinstance(self.avg_ms, Unset):
            avg_ms = UNSET
        else:
            avg_ms = self.avg_ms

        max_ms: int | None | Unset
        if isinstance(self.max_ms, Unset):
            max_ms = UNSET
        else:
            max_ms = self.max_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avg_ms is not UNSET:
            field_dict["avgMs"] = avg_ms
        if max_ms is not UNSET:
            field_dict["maxMs"] = max_ms

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_avg_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        avg_ms = _parse_avg_ms(d.pop("avgMs", UNSET))

        def _parse_max_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_ms = _parse_max_ms(d.pop("maxMs", UNSET))

        cdp_sync_duration_statistics_model = cls(
            avg_ms=avg_ms,
            max_ms=max_ms,
        )

        cdp_sync_duration_statistics_model.additional_properties = d
        return cdp_sync_duration_statistics_model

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
