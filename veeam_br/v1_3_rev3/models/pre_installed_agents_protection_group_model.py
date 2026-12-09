from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_protection_group_type import EProtectionGroupType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pre_installed_agents_advanced_protection_group_settings_model import (
        PreInstalledAgentsAdvancedProtectionGroupSettingsModel,
    )


T = TypeVar("T", bound="PreInstalledAgentsProtectionGroupModel")


@_attrs_define
class PreInstalledAgentsProtectionGroupModel:
    """Protection group with pre-installed agents.

    Attributes:
        id (UUID): Protection group ID.
        name (str): Protection group name.
        description (str): Protection group description.
        type_ (EProtectionGroupType): Protection group type
        is_disabled (bool | Unset): If `true`, the protection group is disabled
        advanced_settings (PreInstalledAgentsAdvancedProtectionGroupSettingsModel | Unset): Advanced settings for the
            protection group with pre-installed agents.
    """

    id: UUID
    name: str
    description: str
    type_: EProtectionGroupType
    is_disabled: bool | Unset = UNSET
    advanced_settings: (
        PreInstalledAgentsAdvancedProtectionGroupSettingsModel | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        description = self.description

        type_ = self.type_.value

        is_disabled = self.is_disabled

        advanced_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advanced_settings, Unset):
            advanced_settings = self.advanced_settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "type": type_,
            }
        )
        if is_disabled is not UNSET:
            field_dict["isDisabled"] = is_disabled
        if advanced_settings is not UNSET:
            field_dict["advancedSettings"] = advanced_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pre_installed_agents_advanced_protection_group_settings_model import (
            PreInstalledAgentsAdvancedProtectionGroupSettingsModel,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        description = d.pop("description")

        type_ = EProtectionGroupType(d.pop("type"))

        is_disabled = d.pop("isDisabled", UNSET)

        _advanced_settings = d.pop("advancedSettings", UNSET)
        advanced_settings: (
            PreInstalledAgentsAdvancedProtectionGroupSettingsModel | Unset
        )
        if isinstance(_advanced_settings, Unset):
            advanced_settings = UNSET
        else:
            advanced_settings = (
                PreInstalledAgentsAdvancedProtectionGroupSettingsModel.from_dict(
                    _advanced_settings
                )
            )

        pre_installed_agents_protection_group_model = cls(
            id=id,
            name=name,
            description=description,
            type_=type_,
            is_disabled=is_disabled,
            advanced_settings=advanced_settings,
        )

        pre_installed_agents_protection_group_model.additional_properties = d
        return pre_installed_agents_protection_group_model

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
