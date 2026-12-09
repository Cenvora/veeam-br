from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_type import EJobType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.job_scripts_settings_model import JobScriptsSettingsModel
    from ..models.storage_copy_job_notification_settings_model import (
        StorageCopyJobNotificationSettingsModel,
    )
    from ..models.storage_copy_job_schedule_model import StorageCopyJobScheduleModel
    from ..models.storage_copy_maintenance_settings_model import (
        StorageCopyMaintenanceSettingsModel,
    )
    from ..models.storage_copy_mapping_model import StorageCopyMappingModel


T = TypeVar("T", bound="StorageCopyJobModel")


@_attrs_define
class StorageCopyJobModel:
    """Storage copy job.

    Attributes:
        id (UUID): Job ID.
        name (str): Name of the job.
        type_ (EJobType): Type of the job.
        storage_mappings (list[StorageCopyMappingModel]): Array of mappings between source and target deduplicating
            storage repositories.
        is_disabled (bool | Unset): If `true`, the job is disabled.
        description (str | Unset): Description of the job.
        maintenance (StorageCopyMaintenanceSettingsModel | Unset): Maintenance settings for the storage copy job.
        schedule (StorageCopyJobScheduleModel | Unset): Schedule of the storage copy job. If the schedule is disabled,
            the job copies data continuously. If the schedule is enabled, the job runs only within the specified backup
            window.
        notifications (StorageCopyJobNotificationSettingsModel | Unset): Notification settings for the storage copy job.
        scripts (JobScriptsSettingsModel | Unset): Script settings.<ul><li>`preCommand` — script executed before the
            job</li><li>`postCommand` — script executed after the job</li></ul>
    """

    id: UUID
    name: str
    type_: EJobType
    storage_mappings: list[StorageCopyMappingModel]
    is_disabled: bool | Unset = UNSET
    description: str | Unset = UNSET
    maintenance: StorageCopyMaintenanceSettingsModel | Unset = UNSET
    schedule: StorageCopyJobScheduleModel | Unset = UNSET
    notifications: StorageCopyJobNotificationSettingsModel | Unset = UNSET
    scripts: JobScriptsSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        storage_mappings = []
        for storage_mappings_item_data in self.storage_mappings:
            storage_mappings_item = storage_mappings_item_data.to_dict()
            storage_mappings.append(storage_mappings_item)

        is_disabled = self.is_disabled

        description = self.description

        maintenance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.maintenance, Unset):
            maintenance = self.maintenance.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        notifications: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notifications, Unset):
            notifications = self.notifications.to_dict()

        scripts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scripts, Unset):
            scripts = self.scripts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
                "storageMappings": storage_mappings,
            }
        )
        if is_disabled is not UNSET:
            field_dict["isDisabled"] = is_disabled
        if description is not UNSET:
            field_dict["description"] = description
        if maintenance is not UNSET:
            field_dict["maintenance"] = maintenance
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if notifications is not UNSET:
            field_dict["notifications"] = notifications
        if scripts is not UNSET:
            field_dict["scripts"] = scripts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.job_scripts_settings_model import JobScriptsSettingsModel
        from ..models.storage_copy_job_notification_settings_model import (
            StorageCopyJobNotificationSettingsModel,
        )
        from ..models.storage_copy_job_schedule_model import StorageCopyJobScheduleModel
        from ..models.storage_copy_maintenance_settings_model import (
            StorageCopyMaintenanceSettingsModel,
        )
        from ..models.storage_copy_mapping_model import StorageCopyMappingModel

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = EJobType(d.pop("type"))

        storage_mappings = []
        _storage_mappings = d.pop("storageMappings")
        for storage_mappings_item_data in _storage_mappings:
            storage_mappings_item = StorageCopyMappingModel.from_dict(
                storage_mappings_item_data
            )

            storage_mappings.append(storage_mappings_item)

        is_disabled = d.pop("isDisabled", UNSET)

        description = d.pop("description", UNSET)

        _maintenance = d.pop("maintenance", UNSET)
        maintenance: StorageCopyMaintenanceSettingsModel | Unset
        if isinstance(_maintenance, Unset):
            maintenance = UNSET
        else:
            maintenance = StorageCopyMaintenanceSettingsModel.from_dict(_maintenance)

        _schedule = d.pop("schedule", UNSET)
        schedule: StorageCopyJobScheduleModel | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = StorageCopyJobScheduleModel.from_dict(_schedule)

        _notifications = d.pop("notifications", UNSET)
        notifications: StorageCopyJobNotificationSettingsModel | Unset
        if isinstance(_notifications, Unset):
            notifications = UNSET
        else:
            notifications = StorageCopyJobNotificationSettingsModel.from_dict(
                _notifications
            )

        _scripts = d.pop("scripts", UNSET)
        scripts: JobScriptsSettingsModel | Unset
        if isinstance(_scripts, Unset):
            scripts = UNSET
        else:
            scripts = JobScriptsSettingsModel.from_dict(_scripts)

        storage_copy_job_model = cls(
            id=id,
            name=name,
            type_=type_,
            storage_mappings=storage_mappings,
            is_disabled=is_disabled,
            description=description,
            maintenance=maintenance,
            schedule=schedule,
            notifications=notifications,
            scripts=scripts,
        )

        storage_copy_job_model.additional_properties = d
        return storage_copy_job_model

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
