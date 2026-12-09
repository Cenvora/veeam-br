from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MacAgentBackupJobPersonalFilesExclusionModel")


@_attrs_define
class MacAgentBackupJobPersonalFilesExclusionModel:
    """Personal data that you want to exclude from the backup scope.

    Attributes:
        network_storages (bool | Unset): If `true`, network shared folders are excluded from the backup scope.
    """

    network_storages: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_storages = self.network_storages

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network_storages is not UNSET:
            field_dict["networkStorages"] = network_storages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_storages = d.pop("networkStorages", UNSET)

        mac_agent_backup_job_personal_files_exclusion_model = cls(
            network_storages=network_storages,
        )

        mac_agent_backup_job_personal_files_exclusion_model.additional_properties = d
        return mac_agent_backup_job_personal_files_exclusion_model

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
