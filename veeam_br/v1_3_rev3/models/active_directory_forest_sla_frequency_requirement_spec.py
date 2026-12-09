from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_sla_frequency_unit import (
    EActiveDirectorySlaFrequencyUnit,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ActiveDirectoryForestSlaFrequencyRequirementSpec")


@_attrs_define
class ActiveDirectoryForestSlaFrequencyRequirementSpec:
    """Required backup frequency for jobs that protect domain controllers of the forest. You can specify only one interval.
    If `unit` is `Minutes`, `interval` must be from 60 to 9999. For other units, `interval` must be from 1 to 9999.

        Attributes:
            is_enabled (bool): If `true`, Veeam Backup & Replication checks the backup frequency. By default, the backup
                frequency is not checked. Default: False.
            interval (int | None | Unset): Number of `unit` time units defining the maximum allowed time between backups.
                Required if `isEnabled` is `true`. Must be between 60 and 9999 inclusive when `unit` is `Minutes`, and between 1
                and 9999 inclusive otherwise.
            unit (EActiveDirectorySlaFrequencyUnit | Unset): Unit of the required backup frequency interval.
    """

    is_enabled: bool = False
    interval: int | None | Unset = UNSET
    unit: EActiveDirectorySlaFrequencyUnit | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        interval: int | None | Unset
        if isinstance(self.interval, Unset):
            interval = UNSET
        else:
            interval = self.interval

        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
            }
        )
        if interval is not UNSET:
            field_dict["interval"] = interval
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        def _parse_interval(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        interval = _parse_interval(d.pop("interval", UNSET))

        _unit = d.pop("unit", UNSET)
        unit: EActiveDirectorySlaFrequencyUnit | Unset
        if isinstance(_unit, Unset):
            unit = UNSET
        else:
            unit = EActiveDirectorySlaFrequencyUnit(_unit)

        active_directory_forest_sla_frequency_requirement_spec = cls(
            is_enabled=is_enabled,
            interval=interval,
            unit=unit,
        )

        active_directory_forest_sla_frequency_requirement_spec.additional_properties = d
        return active_directory_forest_sla_frequency_requirement_spec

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
