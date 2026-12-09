from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageCopyMaintenanceSettingsModel")


@_attrs_define
class StorageCopyMaintenanceSettingsModel:
    """Maintenance settings for the storage copy job.

    Attributes:
        health_check_enabled (bool | Unset): If `true`, the periodic health check of the most recent restore point is
            enabled.
        keep_secondary_copies_enabled (bool | Unset): If `true`, deleted source restore points are retained in the
            target repository for the number of days specified in `keepSecondaryCopiesForDays`.
        keep_secondary_copies_for_days (int | Unset): Number of days to keep secondary copies of deleted source restore
            points in the target repository.
    """

    health_check_enabled: bool | Unset = UNSET
    keep_secondary_copies_enabled: bool | Unset = UNSET
    keep_secondary_copies_for_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        health_check_enabled = self.health_check_enabled

        keep_secondary_copies_enabled = self.keep_secondary_copies_enabled

        keep_secondary_copies_for_days = self.keep_secondary_copies_for_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if health_check_enabled is not UNSET:
            field_dict["healthCheckEnabled"] = health_check_enabled
        if keep_secondary_copies_enabled is not UNSET:
            field_dict["keepSecondaryCopiesEnabled"] = keep_secondary_copies_enabled
        if keep_secondary_copies_for_days is not UNSET:
            field_dict["keepSecondaryCopiesForDays"] = keep_secondary_copies_for_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        health_check_enabled = d.pop("healthCheckEnabled", UNSET)

        keep_secondary_copies_enabled = d.pop("keepSecondaryCopiesEnabled", UNSET)

        keep_secondary_copies_for_days = d.pop("keepSecondaryCopiesForDays", UNSET)

        storage_copy_maintenance_settings_model = cls(
            health_check_enabled=health_check_enabled,
            keep_secondary_copies_enabled=keep_secondary_copies_enabled,
            keep_secondary_copies_for_days=keep_secondary_copies_for_days,
        )

        storage_copy_maintenance_settings_model.additional_properties = d
        return storage_copy_maintenance_settings_model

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
