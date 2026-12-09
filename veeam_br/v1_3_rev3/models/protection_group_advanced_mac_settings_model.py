from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_speed_unit import ESpeedUnit
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProtectionGroupAdvancedMacSettingsModel")


@_attrs_define
class ProtectionGroupAdvancedMacSettingsModel:
    """Advanced settings for Veeam Agent for Mac machines.

    Attributes:
        throttling_enabled (bool | Unset): If `true`, bandwidth limit is enabled.
        throttling_unit (ESpeedUnit | Unset): Traffic speed unit.
        throttling_value (int | Unset): Bandwidth limit value.
    """

    throttling_enabled: bool | Unset = UNSET
    throttling_unit: ESpeedUnit | Unset = UNSET
    throttling_value: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        throttling_enabled = self.throttling_enabled

        throttling_unit: str | Unset = UNSET
        if not isinstance(self.throttling_unit, Unset):
            throttling_unit = self.throttling_unit.value

        throttling_value = self.throttling_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if throttling_enabled is not UNSET:
            field_dict["throttlingEnabled"] = throttling_enabled
        if throttling_unit is not UNSET:
            field_dict["throttlingUnit"] = throttling_unit
        if throttling_value is not UNSET:
            field_dict["throttlingValue"] = throttling_value

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        throttling_enabled = d.pop("throttlingEnabled", UNSET)

        _throttling_unit = d.pop("throttlingUnit", UNSET)
        throttling_unit: ESpeedUnit | Unset
        if isinstance(_throttling_unit, Unset):
            throttling_unit = UNSET
        else:
            throttling_unit = ESpeedUnit(_throttling_unit)

        throttling_value = d.pop("throttlingValue", UNSET)

        protection_group_advanced_mac_settings_model = cls(
            throttling_enabled=throttling_enabled,
            throttling_unit=throttling_unit,
            throttling_value=throttling_value,
        )

        protection_group_advanced_mac_settings_model.additional_properties = d
        return protection_group_advanced_mac_settings_model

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
