from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_type import EJobType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_schedule_model import BackupScheduleModel
    from ..models.plugin_platform_backup_job_advanced_settings_model import (
        PluginPlatformBackupJobAdvancedSettingsModel,
    )
    from ..models.plugin_platform_backup_job_objects_model import (
        PluginPlatformBackupJobObjectsModel,
    )
    from ..models.plugin_platform_backup_job_storage_model import (
        PluginPlatformBackupJobStorageModel,
    )


T = TypeVar("T", bound="RedHatOpenStackBackupJobModel")


@_attrs_define
class RedHatOpenStackBackupJobModel:
    """Red Hat OpenStack backup job.

    Attributes:
        id (UUID): Job ID.
        name (str): Name of the job.
        type_ (EJobType): Type of the job.
        description (str): Description of the job.
        objects (PluginPlatformBackupJobObjectsModel): Objects included in and excluded from a Red Hat OpenStack or
            Virtuozzo backup job.
        storage (PluginPlatformBackupJobStorageModel): Storage settings for a Red Hat OpenStack or Virtuozzo backup job.
        is_disabled (bool | Unset): If `true`, the job is disabled.
        advanced_settings (PluginPlatformBackupJobAdvancedSettingsModel | Unset): Advanced settings for a Red Hat
            OpenStack or Virtuozzo backup job.
        schedule (BackupScheduleModel | Unset): Job scheduling options.
    """

    id: UUID
    name: str
    type_: EJobType
    description: str
    objects: PluginPlatformBackupJobObjectsModel
    storage: PluginPlatformBackupJobStorageModel
    is_disabled: bool | Unset = UNSET
    advanced_settings: PluginPlatformBackupJobAdvancedSettingsModel | Unset = UNSET
    schedule: BackupScheduleModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        description = self.description

        objects = self.objects.to_dict()

        storage = self.storage.to_dict()

        is_disabled = self.is_disabled

        advanced_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advanced_settings, Unset):
            advanced_settings = self.advanced_settings.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
                "description": description,
                "objects": objects,
                "storage": storage,
            }
        )
        if is_disabled is not UNSET:
            field_dict["isDisabled"] = is_disabled
        if advanced_settings is not UNSET:
            field_dict["advancedSettings"] = advanced_settings
        if schedule is not UNSET:
            field_dict["schedule"] = schedule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_schedule_model import BackupScheduleModel
        from ..models.plugin_platform_backup_job_advanced_settings_model import (
            PluginPlatformBackupJobAdvancedSettingsModel,
        )
        from ..models.plugin_platform_backup_job_objects_model import (
            PluginPlatformBackupJobObjectsModel,
        )
        from ..models.plugin_platform_backup_job_storage_model import (
            PluginPlatformBackupJobStorageModel,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = EJobType(d.pop("type"))

        description = d.pop("description")

        objects = PluginPlatformBackupJobObjectsModel.from_dict(d.pop("objects"))

        storage = PluginPlatformBackupJobStorageModel.from_dict(d.pop("storage"))

        is_disabled = d.pop("isDisabled", UNSET)

        _advanced_settings = d.pop("advancedSettings", UNSET)
        advanced_settings: PluginPlatformBackupJobAdvancedSettingsModel | Unset
        if isinstance(_advanced_settings, Unset):
            advanced_settings = UNSET
        else:
            advanced_settings = PluginPlatformBackupJobAdvancedSettingsModel.from_dict(
                _advanced_settings
            )

        _schedule = d.pop("schedule", UNSET)
        schedule: BackupScheduleModel | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = BackupScheduleModel.from_dict(_schedule)

        red_hat_open_stack_backup_job_model = cls(
            id=id,
            name=name,
            type_=type_,
            description=description,
            objects=objects,
            storage=storage,
            is_disabled=is_disabled,
            advanced_settings=advanced_settings,
            schedule=schedule,
        )

        red_hat_open_stack_backup_job_model.additional_properties = d
        return red_hat_open_stack_backup_job_model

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
