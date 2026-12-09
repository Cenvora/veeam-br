from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_proxies_settings_model import BackupProxiesSettingsModel
    from ..models.cdp_policy_advanced_settings_model import (
        CdpPolicyAdvancedSettingsModel,
    )


T = TypeVar("T", bound="VSphereCdpPolicySettingsModel")


@_attrs_define
class VSphereCdpPolicySettingsModel:
    """VMware vSphere CDP policy settings.

    Attributes:
        source_proxies (BackupProxiesSettingsModel): Backup proxy settings.
        target_proxies (BackupProxiesSettingsModel): Backup proxy settings.
        replica_suffix (str | Unset): Suffix appended to the name of the VMware vSphere replica VM.
        advanced_settings (CdpPolicyAdvancedSettingsModel | Unset): Advanced settings for a CDP policy.
    """

    source_proxies: BackupProxiesSettingsModel
    target_proxies: BackupProxiesSettingsModel
    replica_suffix: str | Unset = UNSET
    advanced_settings: CdpPolicyAdvancedSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_proxies = self.source_proxies.to_dict()

        target_proxies = self.target_proxies.to_dict()

        replica_suffix = self.replica_suffix

        advanced_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advanced_settings, Unset):
            advanced_settings = self.advanced_settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sourceProxies": source_proxies,
                "targetProxies": target_proxies,
            }
        )
        if replica_suffix is not UNSET:
            field_dict["replicaSuffix"] = replica_suffix
        if advanced_settings is not UNSET:
            field_dict["advancedSettings"] = advanced_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_proxies_settings_model import BackupProxiesSettingsModel
        from ..models.cdp_policy_advanced_settings_model import (
            CdpPolicyAdvancedSettingsModel,
        )

        d = dict(src_dict)
        source_proxies = BackupProxiesSettingsModel.from_dict(d.pop("sourceProxies"))

        target_proxies = BackupProxiesSettingsModel.from_dict(d.pop("targetProxies"))

        replica_suffix = d.pop("replicaSuffix", UNSET)

        _advanced_settings = d.pop("advancedSettings", UNSET)
        advanced_settings: CdpPolicyAdvancedSettingsModel | Unset
        if isinstance(_advanced_settings, Unset):
            advanced_settings = UNSET
        else:
            advanced_settings = CdpPolicyAdvancedSettingsModel.from_dict(
                _advanced_settings
            )

        v_sphere_cdp_policy_settings_model = cls(
            source_proxies=source_proxies,
            target_proxies=target_proxies,
            replica_suffix=replica_suffix,
            advanced_settings=advanced_settings,
        )

        v_sphere_cdp_policy_settings_model.additional_properties = d
        return v_sphere_cdp_policy_settings_model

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
