from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_oracle_rman_backup_mode import EOracleRmanBackupMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_full_settings_model import ActiveFullSettingsModel


T = TypeVar("T", bound="OracleRmanBackupPolicyBackupSettingsModel")


@_attrs_define
class OracleRmanBackupPolicyBackupSettingsModel:
    """Oracle RMAN application backup policy backup settings.

    Attributes:
        full_backup_schedule (ActiveFullSettingsModel | Unset): Active full backup settings.
        backup_mode (EOracleRmanBackupMode | Unset): Backup mode of the Oracle RMAN application backup policy.
    """

    full_backup_schedule: ActiveFullSettingsModel | Unset = UNSET
    backup_mode: EOracleRmanBackupMode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        full_backup_schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.full_backup_schedule, Unset):
            full_backup_schedule = self.full_backup_schedule.to_dict()

        backup_mode: str | Unset = UNSET
        if not isinstance(self.backup_mode, Unset):
            backup_mode = self.backup_mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if full_backup_schedule is not UNSET:
            field_dict["fullBackupSchedule"] = full_backup_schedule
        if backup_mode is not UNSET:
            field_dict["backupMode"] = backup_mode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_full_settings_model import ActiveFullSettingsModel

        d = dict(src_dict)
        _full_backup_schedule = d.pop("fullBackupSchedule", UNSET)
        full_backup_schedule: ActiveFullSettingsModel | Unset
        if isinstance(_full_backup_schedule, Unset):
            full_backup_schedule = UNSET
        else:
            full_backup_schedule = ActiveFullSettingsModel.from_dict(
                _full_backup_schedule
            )

        _backup_mode = d.pop("backupMode", UNSET)
        backup_mode: EOracleRmanBackupMode | Unset
        if isinstance(_backup_mode, Unset):
            backup_mode = UNSET
        else:
            backup_mode = EOracleRmanBackupMode(_backup_mode)

        oracle_rman_backup_policy_backup_settings_model = cls(
            full_backup_schedule=full_backup_schedule,
            backup_mode=backup_mode,
        )

        oracle_rman_backup_policy_backup_settings_model.additional_properties = d
        return oracle_rman_backup_policy_backup_settings_model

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
