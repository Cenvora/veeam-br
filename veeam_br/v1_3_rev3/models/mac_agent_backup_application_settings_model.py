from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_object_model import AgentObjectModel
    from ..models.mac_agent_backup_script_settings_model import (
        MacAgentBackupScriptSettingsModel,
    )


T = TypeVar("T", bound="MacAgentBackupApplicationSettingsModel")


@_attrs_define
class MacAgentBackupApplicationSettingsModel:
    """Script settings for a protected Mac computer. Veeam Agent for Mac does not support application-aware processing of
    databases, so you can configure only pre-job and post-job scripts.

        Attributes:
            machine_object (AgentObjectModel): Agent-managed object.
            scripts (MacAgentBackupScriptSettingsModel | Unset): Pre-job and post-job script settings for a protected Mac
                computer. Pre-freeze and post-thaw scripts are not available for Veeam Agent for Mac. Veeam Agent for Mac does
                not require guest OS credentials to run the scripts.
    """

    machine_object: AgentObjectModel
    scripts: MacAgentBackupScriptSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        machine_object = self.machine_object.to_dict()

        scripts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scripts, Unset):
            scripts = self.scripts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "machineObject": machine_object,
            }
        )
        if scripts is not UNSET:
            field_dict["scripts"] = scripts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agent_object_model import AgentObjectModel
        from ..models.mac_agent_backup_script_settings_model import (
            MacAgentBackupScriptSettingsModel,
        )

        d = dict(src_dict)
        machine_object = AgentObjectModel.from_dict(d.pop("machineObject"))

        _scripts = d.pop("scripts", UNSET)
        scripts: MacAgentBackupScriptSettingsModel | Unset
        if isinstance(_scripts, Unset):
            scripts = UNSET
        else:
            scripts = MacAgentBackupScriptSettingsModel.from_dict(_scripts)

        mac_agent_backup_application_settings_model = cls(
            machine_object=machine_object,
            scripts=scripts,
        )

        mac_agent_backup_application_settings_model.additional_properties = d
        return mac_agent_backup_application_settings_model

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
