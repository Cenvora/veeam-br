from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_job_script_model import BackupJobScriptModel


T = TypeVar("T", bound="MacAgentBackupScriptSettingsModel")


@_attrs_define
class MacAgentBackupScriptSettingsModel:
    """Pre-job and post-job script settings for a protected Mac computer. Pre-freeze and post-thaw scripts are not
    available for Veeam Agent for Mac. Veeam Agent for Mac does not require guest OS credentials to run the scripts.

        Attributes:
            is_execution_enabled (bool | Unset): If `true`, execution of the pre-job and post-job scripts is enabled.
            job_scripts (BackupJobScriptModel | Unset): Paths to pre-freeze and post-thaw scripts.
    """

    is_execution_enabled: bool | Unset = UNSET
    job_scripts: BackupJobScriptModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_execution_enabled = self.is_execution_enabled

        job_scripts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.job_scripts, Unset):
            job_scripts = self.job_scripts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if is_execution_enabled is not UNSET:
            field_dict["isExecutionEnabled"] = is_execution_enabled
        if job_scripts is not UNSET:
            field_dict["jobScripts"] = job_scripts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.backup_job_script_model import BackupJobScriptModel

        d = dict(src_dict)
        is_execution_enabled = d.pop("isExecutionEnabled", UNSET)

        _job_scripts = d.pop("jobScripts", UNSET)
        job_scripts: BackupJobScriptModel | Unset
        if isinstance(_job_scripts, Unset):
            job_scripts = UNSET
        else:
            job_scripts = BackupJobScriptModel.from_dict(_job_scripts)

        mac_agent_backup_script_settings_model = cls(
            is_execution_enabled=is_execution_enabled,
            job_scripts=job_scripts,
        )

        mac_agent_backup_script_settings_model.additional_properties = d
        return mac_agent_backup_script_settings_model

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
