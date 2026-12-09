from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mac_agent_backup_job_personal_files_exclusion_model import (
        MacAgentBackupJobPersonalFilesExclusionModel,
    )
    from ..models.mac_agent_backup_job_personal_files_inclusion_model import (
        MacAgentBackupJobPersonalFilesInclusionModel,
    )


T = TypeVar("T", bound="MacAgentBackupJobPersonalFilesSettingsModel")


@_attrs_define
class MacAgentBackupJobPersonalFilesSettingsModel:
    """Personal data of users backed up with a Veeam Agent for Mac backup policy.

    Attributes:
        backup_personal_files (bool | Unset): If `true`, the backup policy backs up personal files of users according to
            the `includes` and `excludes` settings. If `false`, the backup policy does not back up personal files.
        includes (MacAgentBackupJobPersonalFilesInclusionModel | Unset): User profile folders that you want to include
            in the backup scope.
        excludes (MacAgentBackupJobPersonalFilesExclusionModel | Unset): Personal data that you want to exclude from the
            backup scope.
    """

    backup_personal_files: bool | Unset = UNSET
    includes: MacAgentBackupJobPersonalFilesInclusionModel | Unset = UNSET
    excludes: MacAgentBackupJobPersonalFilesExclusionModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backup_personal_files = self.backup_personal_files

        includes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.includes, Unset):
            includes = self.includes.to_dict()

        excludes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.excludes, Unset):
            excludes = self.excludes.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup_personal_files is not UNSET:
            field_dict["backupPersonalFiles"] = backup_personal_files
        if includes is not UNSET:
            field_dict["includes"] = includes
        if excludes is not UNSET:
            field_dict["excludes"] = excludes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mac_agent_backup_job_personal_files_exclusion_model import (
            MacAgentBackupJobPersonalFilesExclusionModel,
        )
        from ..models.mac_agent_backup_job_personal_files_inclusion_model import (
            MacAgentBackupJobPersonalFilesInclusionModel,
        )

        d = dict(src_dict)
        backup_personal_files = d.pop("backupPersonalFiles", UNSET)

        _includes = d.pop("includes", UNSET)
        includes: MacAgentBackupJobPersonalFilesInclusionModel | Unset
        if isinstance(_includes, Unset):
            includes = UNSET
        else:
            includes = MacAgentBackupJobPersonalFilesInclusionModel.from_dict(_includes)

        _excludes = d.pop("excludes", UNSET)
        excludes: MacAgentBackupJobPersonalFilesExclusionModel | Unset
        if isinstance(_excludes, Unset):
            excludes = UNSET
        else:
            excludes = MacAgentBackupJobPersonalFilesExclusionModel.from_dict(_excludes)

        mac_agent_backup_job_personal_files_settings_model = cls(
            backup_personal_files=backup_personal_files,
            includes=includes,
            excludes=excludes,
        )

        mac_agent_backup_job_personal_files_settings_model.additional_properties = d
        return mac_agent_backup_job_personal_files_settings_model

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
