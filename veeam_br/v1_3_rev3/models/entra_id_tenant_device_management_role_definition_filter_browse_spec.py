from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EntraIdTenantDeviceManagementRoleDefinitionFilterBrowseSpec")


@_attrs_define
class EntraIdTenantDeviceManagementRoleDefinitionFilterBrowseSpec:
    """Filtering options.

    Attributes:
        display_name (str | Unset): Intune role definition display name.
        description (str | Unset): Intune role definition description.
        is_built_in (bool | Unset): If `true`, the role is built-in.
    """

    display_name: str | Unset = UNSET
    description: str | Unset = UNSET
    is_built_in: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        description = self.description

        is_built_in = self.is_built_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if description is not UNSET:
            field_dict["description"] = description
        if is_built_in is not UNSET:
            field_dict["isBuiltIn"] = is_built_in

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_name = d.pop("displayName", UNSET)

        description = d.pop("description", UNSET)

        is_built_in = d.pop("isBuiltIn", UNSET)

        entra_id_tenant_device_management_role_definition_filter_browse_spec = cls(
            display_name=display_name,
            description=description,
            is_built_in=is_built_in,
        )

        entra_id_tenant_device_management_role_definition_filter_browse_spec.additional_properties = d
        return entra_id_tenant_device_management_role_definition_filter_browse_spec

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
