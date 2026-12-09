from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.role_model import RoleModel


T = TypeVar("T", bound="ApplicationSpec")


@_attrs_define
class ApplicationSpec:
    """Application settings.

    Attributes:
        name (str): Application name. Veeam Backup & Replication shows this name as the initiator of the sessions that
            the application starts. The name must be unique among applications, and the comparison is case-insensitive.
            Leading and trailing whitespace characters are trimmed.
        roles (list[RoleModel]): Array of roles assigned to the application. You can assign the Security Administrator,
            Backup Viewer and Incident API Operator built-in roles or custom roles. You cannot assign built-in and custom
            roles to the same application.
        description (str | Unset): Application description.
    """

    name: str
    roles: list[RoleModel]
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.to_dict()
            roles.append(roles_item)

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "roles": roles,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.role_model import RoleModel

        d = dict(src_dict)
        name = d.pop("name")

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = RoleModel.from_dict(roles_item_data)

            roles.append(roles_item)

        description = d.pop("description", UNSET)

        application_spec = cls(
            name=name,
            roles=roles,
            description=description,
        )

        application_spec.additional_properties = d
        return application_spec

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
