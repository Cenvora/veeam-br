from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.file_backup_job_mask_model import FileBackupJobMaskModel


T = TypeVar("T", bound="WindowsAgentBackupJobPersonalFilesAdvancedSettingsModel")


@_attrs_define
class WindowsAgentBackupJobPersonalFilesAdvancedSettingsModel:
    """Advanced settings for personal data backed up with a Veeam Agent for Microsoft Windows backup job.

    Attributes:
        inclusion_mask (list[FileBackupJobMaskModel] | Unset): Array of masks for files and folders that you want to
            include in the backup scope. If you omit the `type` property of a mask, the mask is processed as a `Wildcard`
            mask — a file name or a mask for a file type, such as `*.docx`. To include a specific file or folder by its
            path, set `type` to `Path`. When you edit the job, specify both the `inclusionMask` and `exclusionMask`
            properties with all masks that you want to keep. If you omit one of these properties, its masks are removed from
            the job.
        exclusion_mask (list[FileBackupJobMaskModel] | Unset): Array of masks for files and folders that you want to
            exclude from the backup scope. If you omit the `type` property of a mask that starts with a volume or a path
            separator, such as `C:\\temp*` or `\\%PROGRAMDATA%\\logs`, the mask is processed as a `Legacy` mask — an
            exclusion path in the format of earlier versions. If you omit the `type` property of any other mask, the mask is
            processed as a `Wildcard` mask — a file name or a mask for a file type. To exclude a specific file or folder by
            its path, set `type` to `Path`. If the job already contains `Path` masks, specify the `type` property for every
            mask when you edit the job. Otherwise, the request fails. When you edit the job, specify both the
            `inclusionMask` and `exclusionMask` properties with all masks that you want to keep. If you omit one of these
            properties, its masks are removed from the job.
        exclude_one_drive (bool | Unset): If `true`, the backup job excludes data stored in the OneDrive folder.
    """

    inclusion_mask: list[FileBackupJobMaskModel] | Unset = UNSET
    exclusion_mask: list[FileBackupJobMaskModel] | Unset = UNSET
    exclude_one_drive: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        inclusion_mask: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inclusion_mask, Unset):
            inclusion_mask = []
            for inclusion_mask_item_data in self.inclusion_mask:
                inclusion_mask_item = inclusion_mask_item_data.to_dict()
                inclusion_mask.append(inclusion_mask_item)

        exclusion_mask: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exclusion_mask, Unset):
            exclusion_mask = []
            for exclusion_mask_item_data in self.exclusion_mask:
                exclusion_mask_item = exclusion_mask_item_data.to_dict()
                exclusion_mask.append(exclusion_mask_item)

        exclude_one_drive = self.exclude_one_drive

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if inclusion_mask is not UNSET:
            field_dict["inclusionMask"] = inclusion_mask
        if exclusion_mask is not UNSET:
            field_dict["exclusionMask"] = exclusion_mask
        if exclude_one_drive is not UNSET:
            field_dict["excludeOneDrive"] = exclude_one_drive

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.file_backup_job_mask_model import FileBackupJobMaskModel

        d = dict(src_dict)
        _inclusion_mask = d.pop("inclusionMask", UNSET)
        inclusion_mask: list[FileBackupJobMaskModel] | Unset = UNSET
        if _inclusion_mask is not UNSET:
            inclusion_mask = []
            for inclusion_mask_item_data in _inclusion_mask:
                inclusion_mask_item = FileBackupJobMaskModel.from_dict(
                    inclusion_mask_item_data
                )

                inclusion_mask.append(inclusion_mask_item)

        _exclusion_mask = d.pop("exclusionMask", UNSET)
        exclusion_mask: list[FileBackupJobMaskModel] | Unset = UNSET
        if _exclusion_mask is not UNSET:
            exclusion_mask = []
            for exclusion_mask_item_data in _exclusion_mask:
                exclusion_mask_item = FileBackupJobMaskModel.from_dict(
                    exclusion_mask_item_data
                )

                exclusion_mask.append(exclusion_mask_item)

        exclude_one_drive = d.pop("excludeOneDrive", UNSET)

        windows_agent_backup_job_personal_files_advanced_settings_model = cls(
            inclusion_mask=inclusion_mask,
            exclusion_mask=exclusion_mask,
            exclude_one_drive=exclude_one_drive,
        )

        windows_agent_backup_job_personal_files_advanced_settings_model.additional_properties = d
        return windows_agent_backup_job_personal_files_advanced_settings_model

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
